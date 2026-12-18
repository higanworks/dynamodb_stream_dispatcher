# Changelog

This file follows the [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format.

## [Unreleased]

## [0.5.0] - 2026-12-18

### Fixed
- **Behavior change:** `DeRecord`: `B` / `BS` values were not base64-decoded; the base64 string was merely converted to bytes. They are now decoded correctly.
- **Behavior change:** `DynamoStreamDispatcher.dispatch`: an `AttributeError` raised inside a handler was swallowed and reported as "Unknown event", and the remaining handlers were skipped. It now propagates as expected.

### Changed
- GitHub Actions: test matrix is now Python 3.11-3.15 (dropped EOL 3.7-3.10, added 3.15).
- GitHub Actions: updated `runs-on` to `ubuntu-26.04` and `actions/checkout` / `actions/setup-python` to v7.

### Added
- Tests for `DynamoStreamDispatcher`.
- `B` / `BS` tests now assert the decoded values.
