import base64
import http.cookiejar
import json
import os
import re
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

KOMGA = "http://127.0.0.1:25600"
PORT = 9100
TIMEOUT = 10
AUTH = "Basic " + base64.b64encode(
    f"{os.environ['KOMGA_USERNAME']}:{os.environ['KOMGA_PASSWORD']}".encode()
).decode()

SUFFIXES = {
    "VALUE": "",
    "COUNT": "_count",
    "TOTAL_TIME": "_sum",
    "TOTAL": "_sum",
    "MAX": "_max",
    "ACTIVE_TASKS": "_active_tasks",
    "DURATION": "_duration",
}

# Spring reuses the session cookie, so only the first call checks the password.
OPENER = urllib.request.build_opener(
    urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())
)


def get(path):
    request = urllib.request.Request(KOMGA + path, headers={"Authorization": AUTH})
    with OPENER.open(request, timeout=TIMEOUT) as response:
        return json.load(response)


def metric_name(name, base_unit, statistic):
    name = re.sub(r"[^a-zA-Z0-9_:]", "_", name.replace(".", "_"))
    if base_unit in ("bytes", "seconds") and not name.endswith("_" + base_unit):
        name += "_" + base_unit
    return name + SUFFIXES.get(statistic, "_" + re.sub(r"[^a-zA-Z0-9_:]", "_", statistic.lower()))


def escape(value):
    return value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


def sample(detail, label=None):
    labels = f'{{{label[0]}="{escape(label[1])}"}}' if label else ""
    return [
        f"{metric_name(detail['name'], detail.get('baseUnit'), m['statistic'])}{labels} {m['value']}"
        for m in detail.get("measurements", [])
    ]


def collect():
    libraries = {library["id"]: library["name"] for library in get("/api/v1/libraries")}
    names = get("/actuator/metrics")["names"]
    lines = ["komga_up 1"]
    for name in names:
        quoted = urllib.parse.quote(name, safe="")
        try:
            detail = get(f"/actuator/metrics/{quoted}")
            lines += sample(detail)
            if not name.startswith("komga."):
                continue
            for tag in detail.get("availableTags", []):
                for value in tag["values"]:
                    query = urllib.parse.quote(f"{tag['tag']}:{value}", safe="")
                    tagged = get(f"/actuator/metrics/{quoted}?tag={query}")
                    shown = libraries.get(value, value) if tag["tag"] == "library" else value
                    lines += sample(tagged, (re.sub(r"[^a-zA-Z0-9_]", "_", tag["tag"]), shown))
        except Exception:
            continue
    return lines


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/metrics":
            self.send_error(404)
            return
        try:
            lines = collect()
        except Exception:
            lines = ["komga_up 0"]
        body = ("\n".join(lines) + "\n").encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; version=0.0.4; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


ThreadingHTTPServer(("", PORT), Handler).serve_forever()
