<div align="center">

# 🧹 Temp File Cleaner

**Reclaim disk space in seconds — find and purge junk files with a single command.**

[![Python](https://img.shields.io/badge/python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![CI](https://github.com/tradingalgoritmico0-create/limpiador-temporales-2026-07-07/actions/workflows/ci.yml/badge.svg)](https://github.com/tradingalgoritmico0-create/limpiador-temporales-2026-07-07/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](https://github.com/tradingalgoritmico0-create/limpiador-temporales-2026-07-07/pulls)

*Zero dependencies · Safe by default · Cross-platform*

</div>

---

## ✨ Features

- 🔍 **Recursive scan** — walks the entire folder tree looking for junk (`.tmp`, `.temp`, `.log`, `.cache`, `.bak`, `Thumbs.db`, `.DS_Store`)
- 🛡️ **Safe by default** — dry-run mode is the default; nothing gets deleted unless you pass `--delete`
- 📊 **Space report** — shows exactly how many MB you free (or would free) per file and in total
- ⚡ **Zero dependencies** — pure Python standard library, runs anywhere Python 3.10+ runs

## 🚀 Quick Start

```bash
git clone https://github.com/tradingalgoritmico0-create/limpiador-temporales-2026-07-07.git
cd limpiador-temporales-2026-07-07
python cleaner.py --help
```

## 📖 Usage

**1. Preview what would be deleted (safe, default):**

```bash
python cleaner.py C:/Users/me/projects
```

```
[encontrado] C:/Users/me/projects/build/app.log (154.2 KB)
[encontrado] C:/Users/me/projects/.cache/index.cache (2048.0 KB)
[encontrado] C:/Users/me/projects/old/backup.bak (512.7 KB)

Se liberaria: 2.65 MB en 3 archivos
```

**2. Actually delete the junk:**

```bash
python cleaner.py C:/Users/me/projects --delete
```

```
[eliminado] C:/Users/me/projects/build/app.log (154.2 KB)
[eliminado] C:/Users/me/projects/.cache/index.cache (2048.0 KB)
[eliminado] C:/Users/me/projects/old/backup.bak (512.7 KB)

Liberado: 2.65 MB en 3 archivos
```

## 🏗️ How It Works

```mermaid
flowchart LR
    A[📁 Target folder] --> B[Recursive glob<br/>per junk pattern]
    B --> C{--delete flag?}
    C -- no --> D[📋 Report only<br/>dry run]
    C -- yes --> E[🗑️ Delete files<br/>+ report freed space]
```

1. The tool matches every file under the target folder against a curated list of junk patterns (`JUNK_PATTERNS` in [cleaner.py](cleaner.py)).
2. Each match is reported with its size. Without `--delete`, **nothing is touched** — you always see the plan first.
3. With `--delete`, files are removed and the total reclaimed space is summarized.

## 🧪 Running Tests

```bash
pip install pytest
pytest -v
```

## 🛠️ Tech Stack

| Component | Choice |
|-----------|--------|
| Language | Python 3.10+ (type-hinted) |
| CLI | `argparse` (stdlib) |
| File matching | `pathlib.rglob` (stdlib) |
| Tests | `pytest` |
| CI | GitHub Actions (3.10 & 3.12 matrix) |

## 📄 License

Released under the [MIT License](LICENSE).

---

<div align="center">

Built by **Daniel Santiago Amaya** — [GitHub](https://github.com/tradingalgoritmico0-create)

</div>
