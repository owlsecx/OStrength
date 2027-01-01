<h1 align="center">🦉 OStrength</h1>

<p align="center"><b>Professional Password Strength Analyzer</b></p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000" alt="Platform Linux"/>
  <img src="https://img.shields.io/badge/Category-OPass-0a0a0a?style=flat-square&labelColor=b30000" alt="Category OPass"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0--only-0a0a0a?style=flat-square&labelColor=b30000" alt="License GPL-3.0-only"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-0a0a0a?style=flat-square&labelColor=b30000" alt="Python 3.8+"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000" alt="OwlSec Toolkit"/>
  <img src="https://img.shields.io/badge/Version-2.0.0-0a0a0a?style=flat-square&labelColor=b30000" alt="Version 2.0.0"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OStrength/releases/tag/v2.0.0"><b>⬇️ Download v2.0.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED USE ONLY** — Use only on systems you own or have explicit written permission to test. Unauthorised use is illegal.

## 📌 Overview

OStrength is a professional password-strength analyzer that scores passwords using Shannon entropy and charset analysis while detecting sequential, repeat and keyboard patterns. It normalizes leetspeak, checks against a 500+ common-password list, and estimates crack time for both online and offline GPU attacks. A built-in generator, batch mode and export to TXT/JSON/CSV/HTML round out the desktop application, which also drives fully from a headless command line for scripting and CI.

---

## ✨ Features

- Shannon-entropy and charset-size analysis with a live, colour-coded strength meter
- Sequential, repeat and keyboard-pattern detection plus leetspeak normalization
- Extended common-password wordlist (500+) for dictionary checks
- Crack-time estimates for online and offline GPU attack scenarios
- Configurable password generator and batch (multi-line) analysis mode
- Export results as TXT, JSON, CSV or HTML; configurable minimum length (8-32)
- Headless CLI: analyze one password (`--check`), a list (`--check-file`), or generate strong passwords (`--generate`), with `--json` / `--csv` output for scripting and CI

---

## ⚙️ Requirements

- **Linux** with a desktop session (GUI); `--self-test` needs no display
- **Python 3.8+** with `tkinter` (on some distributions install the `python3-tk` package); no pip dependencies

## 📥 Install

```bash
git clone https://github.com/owlsecx/OStrength.git
cd OStrength
pip install .          # installs the `OStrength` command
# or run it without installing:
python3 -m ostrength
```

## 🚀 Usage

```bash
OStrength                                   # launch the GUI
OStrength --self-test                       # offline engine self-test
OStrength --check 'Tr0ub4dour&3'            # analyze one password (headless)
OStrength --check-file passwords.txt --csv  # analyze a list → CSV
OStrength --generate 5 --length 24 --json   # generate strong passwords (JSON)

# without installing:
python3 -m ostrength --help
```

## 🗂️ Project layout

A Python package (`ostrength/`): `batch_dialog`, `constants`, `deps`, `engine`, `entry_point`, `export`, `export_dialog`, `generator_dialog`, `gui`, `help_dialog`, `splash`, `utils`.

## 🤝 Feedback and security

Report suspected vulnerabilities privately to **team@owlsec.org**. See the [security policy](https://github.com/owlsecx/owl-os/blob/main/SECURITY.md).

For non-security bugs and suggestions, [open an issue](https://github.com/owlsecx/OStrength/issues).

See [TRUST.md](https://github.com/owlsecx/owl-os/blob/main/TRUST.md) for release verification and licensing information.

## 📦 Part of OwlSec Toolkit

This tool is part of the [OwlSec collection](https://github.com/owlsecx/owl-os#tools) of 313 open-source tools. [Owl OS 1.0 Security Core](https://owlsec.org) includes 275+ original tools and 100+ industry-standard tools.

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC — [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`).
