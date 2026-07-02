<p align="center">
  <img src="https://img.shields.io/badge/Language-Python%203.10%2B-blue?style=for-the-badge&logo=python" alt="Python Version">
  <img src="https://img.shields.io/badge/Topic-File%20I%2FO-red?style=for-the-badge" alt="File I/O">
  <img src="https://img.shields.io/badge/Linter-Flake8-green?style=for-the-badge" alt="Flake8 Standard">
  <img src="https://img.shields.io/badge/Type%20Checking-Mypy-orange?style=for-the-badge" alt="Mypy Checked">
</p>

# Data Archivist — Digital Preservation in the Cyber Archives

**42 Málaga** | **Author:** jmesa-ci
**Version:** 3.0

## 📖 Summary

Preserve digital knowledge by mastering file operations! In the year 2087, data is
humanity's greatest treasure, and as a Data Archivist your mission is to master the
ancient arts of file operations — opening data vaults, reading their contents, writing
new archives, managing I/O streams, and handling the unexpected without losing
precious information.

Each exercise builds on the previous one, progressing from simple file reading to a
secure, context-managed archive access system.

## 🛠 Requirements

- Python 3.10+
- Code respects `flake8` linter standards
- All functions and methods include type hints (checked with `mypy`)
- Functions handle exceptions gracefully; programs must never crash
- Allowed standard types/collections: `str`, `int`, `float`, `list`, `dict`, `set`, `tuple`
- The `with` statement (context manager) is off-limits until Exercise 3, where it becomes
  required

## 📂 Project Structure

```
.
├── ex0/
│   └── ft_ancient_text.py         # Exercise 0: Ancient Text Recovery
├── ex1/
│   └── ft_archive_creation.py     # Exercise 1: Archive Creation
├── ex2/
│   └── ft_stream_management.py    # Exercise 2: Stream Management
├── ex3/
│   └── ft_vault_security.py       # Exercise 3: Vault Security
└── README.md
```

## 🌱 Exercises

### Exercise 0 — Ancient Text Recovery (`ft_ancient_text.py`)
Introduces basic file reading. Takes a filename from the command line, opens it with
`open()`, and displays its content like the `cat` command, wrapped in header/footer
markers. Handles missing argument, too many arguments, and file-access errors
(`FileNotFoundError`, `PermissionError`) via custom exceptions (`NoFile`,
`TooManyArguments`) and built-in ones.

### Exercise 1 — Archive Creation (`ft_archive_creation.py`)
Extends Exercise 0 with file writing. After displaying the file's content, appends a `#`
character to the end of every line, shows the transformed content, then prompts the
user (via `input()`) for a filename to save it to — skipping the save if left empty.

### Exercise 2 — Stream Management (`ft_stream_management.py`)
Refines I/O stream usage: error messages are redirected to `sys.stderr` instead of
standard output (with a clear `[STDERR]`-style prefix), and user input is read directly
from `sys.stdin` (via `sys.stdin.readline()`) instead of using the `input()` built-in.

### Exercise 3 — Vault Security (`ft_vault_security.py`)
Introduces the `with` statement for safe, leak-free file handling. `secure_archive()`
provides unified read/write access to any file, returning a `(success, content)` tuple:
`True` with the file's content or a success message, or `False` with the error message,
for both nonexistent/inaccessible files and successful reads/writes.

## ▶️ Usage

Each exercise can be run independently:

```bash
python3 ex0/ft_ancient_text.py ancient_fragment.txt
python3 ex1/ft_archive_creation.py ancient_fragment.txt
python3 ex2/ft_stream_management.py ancient_fragment.txt
python3 ex3/ft_vault_security.py
```

## ✅ Checks

```bash
flake8 .
mypy .
```

## 🤖 AI Usage Notice

In line with the project's AI Instructions chapter, any AI-assisted code in this
repository was reviewed, tested, and fully understood before submission. AI was used
to reduce repetitive tasks and support learning, not to replace understanding of the
underlying file operation concepts (reading/writing files, standard I/O streams, and
context managers).
