<p align="center">
  <a href="https://agenciailustre.com.br"><img src="logo.png" alt="Ilustre Manutenção" width="128" /></a>
</p>

<h1 align="center">Ilustre Manutenção</h1>

<p align="center">
  Free, open-source system cleaner and security scanner for Windows, macOS, and Linux.
</p>

<p align="center">
  <a href="https://github.com/DisneyMjr/ilustre-manutencao/releases"><img src="https://img.shields.io/github/v/release/DisneyMjr/ilustre-manutencao?style=flat-square" alt="Release" /></a>
  <a href="https://github.com/DisneyMjr/ilustre-manutencao/releases"><img src="https://img.shields.io/github/downloads/DisneyMjr/ilustre-manutencao/total?style=flat-square&label=Downloads" alt="Downloads" /></a>
  <a href="https://github.com/DisneyMjr/ilustre-manutencao/actions"><img src="https://img.shields.io/github/actions/workflow/status/DisneyMjr/ilustre-manutencao/release.yml?style=flat-square&label=Build" alt="Build" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/DisneyMjr/ilustre-manutencao?style=flat-square" alt="License" /></a>
</p>

<p align="center">
  <a href="https://github.com/DisneyMjr/ilustre-manutencao/releases"><b>Download</b></a> &nbsp;&middot;&nbsp;
  <a href="https://agenciailustre.com.br"><b>Website</b></a> &nbsp;&middot;&nbsp;
  <a href="https://agenciailustre.com.br/cleaners"><b>Cleaners</b></a> &nbsp;&middot;&nbsp;
  <a href="CLI.md"><b>CLI</b></a>
</p>

<p align="center">
  <img src="resources/ilustre-manutencao-animated.gif" alt="Ilustre Manutenção Demo" width="800" />
</p>

## Overview

Ilustre Manutenção reclaims disk space, removes malware, and protects your privacy — without ads, bundled software, or upsells. Everything runs locally, and every line of code is open for you to audit.

It covers system, browser, app, and game cache cleaning; registry and startup management; a disk analyzer; a malware scanner; privacy controls; a software updater; performance monitoring; scheduled scans; and a scriptable [CLI](CLI.md). See the [website](https://agenciailustre.com.br) for the full feature list and the [cleaner directory](https://agenciailustre.com.br/cleaners) for every supported app.

Available in 31 languages.

## Install

Download the latest release for your platform from [GitHub Releases](https://github.com/DisneyMjr/ilustre-manutencao/releases).

| Platform | Formats                                    |
| -------- | ------------------------------------------ |
| Windows  | `.exe` installer, portable ZIP or EXE (x64, ARM64) |
| macOS    | `.dmg` (Intel and Apple Silicon)           |
| Linux    | `.AppImage` or `.deb` (x64, arm64)         |

The installer is recommended for automatic updates and scheduled scans on startup. Portable builds keep settings in AppData and are updated manually.

Windows ARM64 builds target Windows 11 on ARM. See [ARM64 build and validation details](docs/windows-arm64.md).

## Contributing

Issues, pull requests, and feature suggestions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and conventions.

Cleaning rules are plain JSON — no code required to add support for a new app. Start with the [Cleaner Rules Guide](rules/RULES.md).

For your own cache folders, including portable apps on another local drive, use **Settings → Custom cleaning folders**. See the [custom-folder guide](CUSTOM-FOLDERS.md) for preview, selection, and Trash recovery instructions.

## Support

For Privacy Shield administrator prompts and permission errors on Mac, see the [macOS permissions guide](docs/macos-permissions.md).

Ilustre Manutenção's desktop tools are free for everyone. If it saves you time, consider [sponsoring development](https://agenciailustre.com.br/sponsors) or starring the repo.

## Disclaimer

Ilustre Manutenção removes files from your system by design. Review items before removal; the software is provided "as is" without warranty, and we accept no liability for data loss or system instability.

## License

[MIT](LICENSE)
