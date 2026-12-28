# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.5.0] 2026-12-28
### Changed
- Python 3.10 or later is required
- aiosonic 1.5, and no pinned versions: aioload installs again on current Python versions
- The duration of a request now includes reading and decompressing the body
- uvloop can be installed as an extra: `pip install aioload[uvloop]`
- `import aioload` no longer installs uvloop for the whole process: only `aioload.main` uses it

### Added
- `aioload.main` accepts a runner class, for custom scripts
- `request_timeout` in the `[http]` section: the limit for a whole request, 60 seconds by default

### Removed
- `aioload.init`
- Support for uvloop older than 0.18, which is ignored

### Fixed
- `sample/dynamic_test.py` did not run
- `--plot` took all the memory when the whole test fitted in one second

## [0.4.0] 2020-12-08
### Updated
- aiosonic dependency to 0.8.1 for bug fixing see [aiosonic Changelog](https://github.com/sonic182/aiosonic/blob/master/CHANGELOG.md#081-2020-12-08)
- updated dependencies in general

## [0.3.3] 2020-01-22
### Fixed
- Fixed dependencies for windows

## [0.3.2] 2020-01-12
### Changed
- Upaded dependencies

## [0.3.1] 2019-08-24
### Changed
- Upaded dependencies

### Fixed
- Timeouts usage http client aiosonic

## [0.3.0] 2019-08-07
### Changed
- Http client to [aiosonic](https://github.com/sonic182/aiosonic)
- Compatibility now from Python>=3.6 (3.5 deprecated)

## [0.2.4] 2019-07-23
### Added
- Precalculate URL param

## [0.2.3] 2019-07-09
### Added
- Tests until reach 100% coverage

## [0.2.2] 2019-07-08
### Changed
- Construct list of request_data items before starting runner

### Added
- uvloop install, optional but recommended

## [0.2.1] 2019-07-07
### Fixed
- Build request inside semaphore, for better results

## [0.2.0] 2019-07-07
### Changed
- Moved script code to Runner class

## [0.1.0] 2019-06-04
### Added
- Load test script
- Charts with pandas and matplotlib

[Unreleased]: https://github.com/sonic182/aioload/compare/0.5.0..HEAD
[0.5.0]: https://github.com/sonic182/aioload/compare/0.4.0..0.5.0
[0.4.0]: https://github.com/sonic182/aioload/compare/0.3.3..0.4.0
[0.3.3]: https://github.com/sonic182/aioload/compare/0.3.2..0.3.3
[0.3.2]: https://github.com/sonic182/aioload/compare/0.3.1..0.3.2
[0.3.1]: https://github.com/sonic182/aioload/compare/0.3.0..0.3.1
[0.3.0]: https://github.com/sonic182/aioload/compare/0.2.4..0.3.0
[0.2.4]: https://github.com/sonic182/aioload/compare/0.2.3..0.2.4
[0.2.3]: https://github.com/sonic182/aioload/compare/0.2.2..0.2.3
[0.2.2]: https://github.com/sonic182/aioload/compare/0.2.1..0.2.2
[0.2.1]: https://github.com/sonic182/aioload/compare/0.2.0..0.2.1
[0.2.0]: https://github.com/sonic182/aioload/compare/0.1.0..0.2.0
[0.1.0]: https://github.com/sonic182/aioload/compare/c35fb0435f96f0ab6e4ff3d35a14c4a0f62dc577..0.1.0
