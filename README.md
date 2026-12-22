<h1 align="center">🦉 OParse</h1>

<p align="center"><b>Owl Data Formatter & Parser</b><br/>
JSON · XML · YAML · TOML · CSV · diff · JMESPath query · schema · encode · flatten · batch</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000" alt="Platform Linux"/>
  <img src="https://img.shields.io/badge/Category-OUtility-0a0a0a?style=flat-square&labelColor=b30000" alt="Category OUtility"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0--only-0a0a0a?style=flat-square&labelColor=b30000" alt="License GPL-3.0-only"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-0a0a0a?style=flat-square&labelColor=b30000" alt="Python 3.8+"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000" alt="OwlSec Toolkit"/>
  <img src="https://img.shields.io/badge/Version-1.0-0a0a0a?style=flat-square&labelColor=b30000" alt="Version 1.0"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OParse/releases/tag/v1.0"><b>⬇️ Download v1.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED USE ONLY** — Only parse and transform data you are permitted to handle. Unauthorised use is illegal.

## 📌 Overview

> 🔓 Fully open source (GNU GPL-3.0) · stdlib-only core; YAML / TOML / JMESPath are optional.

OParse is a one-stop **data formatter and parser** for the five formats you meet
every day — **JSON, XML, YAML, TOML and CSV**. It pretty-prints and validates,
converts between formats, **minifies**, **deep-diffs** two JSON objects, **infers
a schema**, runs **JMESPath** queries, and does **Base64 / hash / URL / hex**
encoding. It also flattens and unflattens nested JSON, handles **NDJSON**, and
resolves **keypath / RFC 6901 JSON Pointer** lookups — plus **batch conversion**
of a whole folder. Runs as an interactive menu with terminal syntax highlighting,
or as a non-interactive CLI.

## 💭 Why I built this

I kept juggling three different websites and a pile of one-liners just to reformat
a JSON blob, turn an XML dump into something readable, or diff two config files.
I wanted a single offline tool that does all of it — convert, validate, query,
diff, inspect — without shipping my data to some online formatter, and that works
with nothing but the Python standard library for the core formats.

## ✨ Features

- **Format / validate** JSON · XML · YAML · TOML with auto-detection
- **Convert** JSON ↔ XML ↔ YAML ↔ TOML and JSON ↔ CSV
- **Minify** JSON or XML with a reduction report
- **Deep diff** two JSON objects (add / del / change / type)
- **Schema inspector** — infer a JSON-Schema-like structure
- **JMESPath** query; **flatten / unflatten**; **NDJSON**; **keypath / JSON Pointer**
- **Encode / decode** — Base64 · MD5 / SHA-1 / SHA-256 / SHA-512 · URL · Hex
- **Batch convert** every file in a folder, with a CSV summary
- Terminal **syntax highlighting**, operation **history**, persistent **settings**
- Interactive menu TUI and a non-interactive CLI

## ⚙️ Requirements

- **Linux**
- Prebuilt binary: nothing else needed
- From source: Python 3.8+, standard library only
- Optional (`pip install .[full]`): `pyyaml`, `toml`, `jmespath`

## 📥 Install

```bash
git clone https://github.com/owlsecx/OParse.git
cd OParse
pip install .          # stdlib-only core
pip install '.[full]'  # + pyyaml, toml, jmespath
# or: python3 -m oparse
```

## 🚀 Usage

```bash
OParse                               # interactive menu
OParse --flatten data.json           # flatten to dotted key paths
OParse --ndjson logs.ndjson          # NDJSON → JSON array
OParse --keypath data.json a.b.0.c   # extract a keypath
OParse --output out/ --flatten x.json  # choose output directory
```

## 🗂️ Project layout

A Python package (`oparse/`): `deps` (pyyaml / toml / jmespath), `colours`,
`config`, `ui_primitives`, `banner`, `help_text`, `highlight`, `io_helpers`,
`detect`, `json_engine`, `xml_engine`, `conversions`, `diff`, `schema`, `query`,
`encoding`, `transforms`, the interactive module files (`modules_convert`,
`modules_analyze`, `modules_batch`, `modules_transform`), `menu`, `cli` and
`entry_point`.

## 🤝 Feedback and security

Report suspected vulnerabilities privately to **team@owlsec.org**. See the [security policy](https://github.com/owlsecx/owl-os/blob/main/SECURITY.md).

For non-security bugs and suggestions, [open an issue](https://github.com/owlsecx/OParse/issues).

See [TRUST.md](https://github.com/owlsecx/owl-os/blob/main/TRUST.md) for release verification and licensing information.

## 📦 Part of OwlSec Toolkit

This tool is part of the [OwlSec collection](https://github.com/owlsecx/owl-os#tools) of 313 open-source tools. [Owl OS 1.0 Security Core](https://owlsec.org) includes 275+ original tools and 100+ industry-standard tools.

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC — [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`).
