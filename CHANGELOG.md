# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.1.7] - 2026-12-30

- Added `activate` / `activate_device` and `deactivate` / `deactivate_device` helpers for `POST /v1/licenses/activate` and `POST /v1/licenses/deactivate`.

## [1.1.6] - 2026-10-20

- Raised minimum floors for `requests`, `pydantic`, `cryptography`, and `PyJWT` to patched Dependabot ranges.
- Synced package `__version__` with `setup.py` (was stuck at 1.0.0).
- Scoped pytest to `tests/` so example scripts are not collected as unit tests.
- CI also runs on the `dev` branch.

## [1.1.5] - 2026-10-11

- Updated Python version badge to 3.11+ and corrected PyPI Homepage/Documentation project URLs.
- Replaced obsolete licensechain-python-sdk badge/install references with licensechain-sdk.

## [1.1.4] - 2026-10-10

- Relicensed public surface under Elastic License 2.0 (ELv2).
- Raised supported Python floor from 3.8 to 3.11; CI matrix 3.11–3.14.
- Package version bump to 1.1.4; added Dependabot for pip and GitHub Actions.

## [1.0.0] - 2026-04-06

- Initial public SDK surface with repository documentation kit.
