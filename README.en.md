# SpoMusic 0.2.1.6

[Español](README.md) · [English](README.en.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

![SpoMusic](art/word.png)

An independent, free and open-source Windows desktop application maintained by FaelWTF. The application is licensed GPL-3.0-only.

## Features

- Graphite-and-purple audio library interface, track selection, metadata and artwork previews.
- Local audio conversion and tagging: MP3, M4A, Opus, FLAC and WAV; file tracking and tag backup.
- Public Spotify metadata lookup, with permitted sources only; HTTPS validation and match checks.
- Eight interface languages with a persistent language preference: Spanish, English, Brazilian Portuguese, French, Russian, Japanese, Simplified Chinese and Traditional Chinese.

Use only your own files, public-domain material or content you have permission to download and convert. Respect each service's terms. Metadata access does not grant rights to recordings, artwork or lyrics. SpoMusic is not a Spotify or YouTube service.

## Install on Windows

[Download the official installer](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6.exe) · [SHA-256 checksums](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SHA256SUMS.txt) · [Application source](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-0.2.1.6-fuentes.zip) · [Installer source and build instructions](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6-fuentes.zip)

Windows x64; internet connection (approximately 145 MB of verified dependency downloads) and at least 650 MB free. No previous Python installation or administrator rights required. Select a writable local parent folder; the installer creates a SpoMusic subfolder (total path at most 80 characters), with optional shortcuts and an uninstaller. It does not overwrite existing files.

**The installer is not digitally signed.** Verify the SHA-256 checksum before running it and do not disable Windows security protections. Third-party binaries are downloaded from their official sites, with verified hashes, under their own licenses.

## Updates

In Settings, manually check for updates or enable/disable startup checks. SpoMusic queries the official stable GitHub release, displays plain-text release notes and opens the official page only at your request. It does not automatically download or execute software.

To upgrade safely: close SpoMusic, back up your own files, verify the new installer, and uninstall the old version from Windows Installed Apps. New or modified personal files and preferences are preserved. Leave residual folders intact and select another writable parent if necessary.

## Run from source

Windows x64, Python 3.11 or newer. In PowerShell from the project directory:

```powershell
python -m venv .entorno
.\.entorno\Scripts\python.exe -m pip install -r requirements.lock.txt
.\.entorno\Scripts\python.exe consola.py diagnostico
.\.entorno\Scripts\python.exe fael.py
```

Version 0.2.1.6 passed 62 automated tests on Windows; all eight interfaces, installation, launch and uninstallation were verified. Tests use synthetic audio and simulated transport, not commercial recordings.

## License and support

Copyright (C) 2026 FaelWTF (Rafael Teherán García). [GPL-3.0-only](LICENSE); [third-party notices](THIRD_PARTY_NOTICES.md). Third-party trademarks and licenses remain with their owners. No additional permission is needed for uses allowed under GPL-3.0-only.

[Release and notes](https://github.com/fael001/SpoMusic/releases/tag/v0.2.1.6) · [Changelog](CHANGELOG.md) · [Report an issue](https://github.com/fael001/SpoMusic/issues). Include version, system, reproduction steps and error text; do not share passwords, credentials, private paths or personal data. For private reports or permission requests outside the license, email **bmw16bmx@gmail.com**.

This localized documentation is maintained on main. The v0.2.1.6 release/tag and its checksum files preserve the exact published build.
