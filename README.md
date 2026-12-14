# Python Tutorial Projects

A collection of small Python exercises and guided projects assembled from practical programming sessions. The examples demonstrate foundational Python concepts and progressively introduce functions, object-oriented programming, data validation, file handling, and basic networking.

> **Attribution note:** This repository is a curated collection of tutorial work. Individual student authorship or contribution has not been assigned in this version. Add accurate contributor credits only after confirming each person's contribution and obtaining their permission to be publicly named.

## Project areas

| Folder | Topics and examples |
|---|---|
| `fundamentals/` | Variables, arithmetic, conditionals, exceptions, imports, and simple calculators |
| `functions-and-logic/` | Functions, validation, string manipulation, algorithms, and configuration dictionaries |
| `object-oriented-programming/` | Classes, objects, encapsulation, budgets, inventories, email simulation, and trackers |
| `data-and-file-handling/` | Structured record validation and reading/writing text files |
| `networking-and-security/` | A basic TCP port-scanning exercise, configured to target localhost by default |

## Requirements

- Python 3.10 or later is recommended.
- The projects use the Python standard library; no third-party packages are required.

## Running a project

Open a terminal in the repository and run an individual script, for example:

```bash
python fundamentals/bill-splitter.py
python object-oriented-programming/email-simulator.py
```

Some scripts request keyboard input. Others run with sample values. Run each script independently.

## Responsible-use and privacy notes

- The port scanner defaults to `127.0.0.1` (your own computer). Do not change the target to another system unless you own it or have explicit authorization to test it.
- Sample names in the file-handling exercise have been anonymized. Medical records in the validation exercise are illustrative sample data, not real patient records.
- Do not add student names, email addresses, student IDs, grades, private datasets, credentials, or other personal information without a clear need and appropriate permission.

## Quality notes

- The ISBN validator contained a syntax/indentation error and an incorrect length check in the supplied archive; these were corrected so the script can run.
- The scripts have been checked for Python syntax after preparation. This is a structural check, not a claim that every exercise has been fully tested against all expected outputs.
- Some exercises are intentionally simple learning examples and can be extended with tests, clearer input handling, and additional documentation.

## Suggested next improvements

1. Add a short learning objective and usage example to each project.
2. Add automated tests for the reusable functions and classes.
3. Add confirmed contributor credits where appropriate.
