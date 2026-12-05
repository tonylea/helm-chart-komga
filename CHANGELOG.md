# Changelog

All notable changes to this project will be documented in this file. See [commit-and-tag-version](https://github.com/absolute-version/commit-and-tag-version) for commit guidelines.

## [1.1.0](https://github.com/tonylea/helm-chart-komga/compare/v1.0.0...v1.1.0) (2026-12-05)

### Features

* add an optional Prometheus metrics sidecar, ServiceMonitor and dashboard ([a5e95da](https://github.com/tonylea/helm-chart-komga/commit/a5e95da8ed016e23e9d44684738f6dda83fc9d9e))
* drop the Grafana dashboard until its contents are agreed ([db14f99](https://github.com/tonylea/helm-chart-komga/commit/db14f99f2fa27c11e4b501e59bceb55d6cfe8762))

### Documentation

* drop the metrics values' comments that restate the README ([90e7958](https://github.com/tonylea/helm-chart-komga/commit/90e795861a099d359021211c8debbd7bbe4d4340))

## 1.0.0 (2026-11-14)

### Features

* deploy Komga with a claim for /config, a list of library volumes, its user and group, and JVM options from values ([a8112d2](https://github.com/tonylea/helm-chart-komga/commit/a8112d2b15a61ca04a3d4ade8e68a774af0f0c4a))

### Documentation

* describe the chart, its values and how to contribute ([3bfcd1f](https://github.com/tonylea/helm-chart-komga/commit/3bfcd1fb3e404243212e2d367f7193f0cac363f0))
* reword the fsGroup line for the en-GB spelling check ([deda325](https://github.com/tonylea/helm-chart-komga/commit/deda3255f0e04e77ce552418a08a65b298e343a1))
* title the README Komga Helm Chart ([44cb4ca](https://github.com/tonylea/helm-chart-komga/commit/44cb4cac54a8f6e7bf60b7c6be6b5d10d53785f7))
