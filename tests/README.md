# Automated Tests

This folder contains automated unit tests for selected Python projects in this repository.

## Requirements

- Python 3.8 or later
- No external packages are required.

## Running the Tests

From the repository's root directory, run:

```bash
python -m unittest discover -s tests -v
```

## Test Coverage

The current test suite contains 19 tests covering three projects:

- **Number Pattern Generator:** input validation and number sequence generation.
- **RPG Calculator:** character name validation, attribute validation, and character creation.
- **User Configuration Manager:** adding, updating, deleting, and viewing settings.

## Note

The test suite currently covers selected projects. It does not imply that every script in the repository has been tested.
