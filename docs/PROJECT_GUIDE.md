# Project Learning Guide

This guide describes the purpose of each script and the Python concepts it demonstrates. The examples are small learning and teaching exercises; they are not presented as production-ready applications.

## Python fundamentals

### `fundamentals/bill-splitter.py`
- **Learning objective:** Calculate a shared bill, add a tip, and divide the final amount among friends.
- **Concepts:** Variables, numeric values, arithmetic operators, and formatted output.
- **Run:** `python fundamentals/bill-splitter.py`
- **Try:** Change the bill components, tip rate, or number of friends and compare the result.

### `fundamentals/employee-profile-generator.py`
- **Learning objective:** Build and display a simple employee profile from stored values.
- **Concepts:** Strings, concatenation, type conversion, f-strings, and string slicing.
- **Run:** `python fundamentals/employee-profile-generator.py`
- **Try:** Change the sample employee details and inspect how the employee code is sliced.

### `fundamentals/errors-and-exceptions.py`
- **Learning objective:** Handle invalid numeric input without allowing a conversion error to terminate the program.
- **Concepts:** `try`, `except`, `int()`, and `ValueError`.
- **Run:** `python fundamentals/errors-and-exceptions.py`
- **Try:** Enter a number, then run it again and enter text.

### `fundamentals/modules-and-datetime.py`
- **Learning objective:** Use Python's standard library to display the current date and time.
- **Concepts:** Imports, modules, and the `datetime` module.
- **Run:** `python fundamentals/modules-and-datetime.py`
- **Try:** Explore other attributes and formatting methods available in `datetime`.

### `fundamentals/movie-ticket-booking-calculator.py`
- **Learning objective:** Explore how eligibility, membership, show time, and seat type affect a ticket calculation.
- **Concepts:** Conditional statements, comparison operators, Boolean logic, and nested conditions.
- **Run:** `python fundamentals/movie-ticket-booking-calculator.py`
- **Try:** Change the age, membership, weekend, show-time, and seat-type values.

### `fundamentals/report-card-printer.py`
- **Learning objective:** Display sample student-related values and inspect their Python data types.
- **Concepts:** Strings, Booleans, integers, floats, `type()`, and `isinstance()`.
- **Run:** `python fundamentals/report-card-printer.py`
- **Try:** Change the sample values and check how their types are reported.

### `fundamentals/travel-weather-planner.py`
- **Learning objective:** Evaluate simple travel choices using distance, weather, and available transport.
- **Concepts:** Variables, comparison operators, Boolean operators, and conditional branching.
- **Run:** `python fundamentals/travel-weather-planner.py`
- **Try:** Change the distance and transport/weather flags to explore the decision logic.

## Functions and logic

### `functions-and-logic/caesar-cipher.py`
- **Learning objective:** Encrypt and decrypt alphabetic text using a Caesar shift.
- **Concepts:** Functions, parameters, return values, string translation, and validation.
- **Run:** `python functions-and-logic/caesar-cipher.py`
- **Try:** Change the sample text and shift, then call `decrypt()` with the same shift.

### `functions-and-logic/functions-and-discount-calculator.py`
- **Learning objective:** Practise defining functions, checking inputs, and calculating a percentage discount.
- **Concepts:** Functions, parameters, return values, conditional validation, and arithmetic.
- **Run:** `python functions-and-logic/functions-and-discount-calculator.py`
- **Try:** Enter different prices and discount percentages, including boundary values.

### `functions-and-logic/isbn-validator.py`
- **Learning objective:** Check an ISBN-10 or ISBN-13 check digit.
- **Concepts:** Functions, loops, lists, string processing, integer conversion, and validation.
- **Run:** `python functions-and-logic/isbn-validator.py`
- **Try:** Enter an ISBN followed by a comma and its length, for example `0306406152,10`.

### `functions-and-logic/number-pattern-generator.py`
- **Learning objective:** Generate a sequence of numbers from a positive integer input to a function.
- **Concepts:** Functions, loops, lists, type checking, and validation.
- **Run:** Import `number_pattern` from this file in a Python session and call `number_pattern(5)`.
- **Try:** Test positive integers, zero, negative values, and non-integer arguments.

### `functions-and-logic/password-strength-analyzer.py`
- **Learning objective:** Examine password characteristics and classify a password according to simple rules.
- **Concepts:** Strings, length checks, character tests, conditionals, and functions.
- **Run:** `python functions-and-logic/password-strength-analyzer.py`
- **Try:** Compare passwords of different lengths and character combinations. This is an educational example, not a complete security assessment.

### `functions-and-logic/pin-extractor.py`
- **Learning objective:** Practise traversing lines and words in text to build a code from word lengths.
- **Concepts:** Strings, splitting, nested loops, indexing, and list accumulation.
- **Run:** Open the file in a Python editor and inspect the `pin_extractor()` function. The current draft builds a list of codes but does not yet return or display it, and its sample call is commented out.
- **Try:** Complete the exercise by returning `secret_codes`, then call the function with a list of multiline strings and inspect the result.

### `functions-and-logic/rpg-character-calculator.py`
- **Learning objective:** Validate a game character's name and distribute a fixed number of attribute points.
- **Concepts:** Functions, loops, type and range validation, string formatting, and return values.
- **Run:** Import `create_character` in a Python session and call `create_character("Hero", 3, 2, 2)`.
- **Try:** Test invalid names, out-of-range stats, and stat totals that do not equal seven.

### `functions-and-logic/user-configuration-manager.py`
- **Learning objective:** Add, update, delete, and display settings stored in a dictionary.
- **Concepts:** Dictionaries, functions, tuples, string methods, loops, and conditional logic.
- **Run:** Import the functions in a Python session and call them with a settings dictionary.
- **Try:** Add a new setting, update an existing one, and attempt to delete a missing key.

## Object-oriented programming

### `object-oriented-programming/budget-app.py`
- **Learning objective:** Model budget categories and transactions, calculate balances, transfer funds, and produce a spending chart.
- **Concepts:** Classes, instance attributes, methods, lists, dictionaries, and formatted strings.
- **Run:** `python object-oriented-programming/budget-app.py`
- **Try:** Create categories, record deposits and withdrawals, and transfer money between categories.

### `object-oriented-programming/email-simulator.py`
- **Learning objective:** Simulate sending, receiving, listing, reading, and deleting emails between users.
- **Concepts:** Classes, object composition, lists, methods, timestamps, and object state.
- **Run:** `python object-oriented-programming/email-simulator.py`
- **Try:** Create users, send an email, inspect an inbox, and mark a message as read.

### `object-oriented-programming/game-character-tracker.py`
- **Learning objective:** Represent a game character and manage attributes such as health, mana, and level.
- **Concepts:** Classes, properties, setters, validation, methods, and object state.
- **Run:** `python object-oriented-programming/game-character-tracker.py`
- **Try:** Create a character, change health and mana, and call its level-up method.

### `object-oriented-programming/musical-instrument-inventory.py`
- **Learning objective:** Represent musical instruments as objects and display information about them.
- **Concepts:** Classes, constructors, instance attributes, and methods.
- **Run:** `python object-oriented-programming/musical-instrument-inventory.py`
- **Try:** Create another instrument object and call its methods.

### `object-oriented-programming/planet-class.py`
- **Learning objective:** Create planet objects, validate their attributes, and describe their orbit.
- **Concepts:** Classes, constructors, type checking, exceptions, methods, and `__str__`.
- **Run:** `python object-oriented-programming/planet-class.py`
- **Try:** Create a planet with valid values, then test an empty name or a non-string value.

### `object-oriented-programming/salary-tracker.py`
- **Learning objective:** Model employees, salary levels, and promotion rules.
- **Concepts:** Classes, class attributes, properties, setters, validation, and special methods.
- **Run:** `python object-oriented-programming/salary-tracker.py`
- **Try:** Create an employee at a different level and explore valid and invalid level changes.

## Data and file handling

### `data-and-file-handling/medical-data-validator.py`
- **Learning objective:** Check whether structured sample medical records follow expected field and value rules.
- **Concepts:** Lists, dictionaries, functions, regular expressions, type checking, and validation.
- **Run:** `python data-and-file-handling/medical-data-validator.py`
- **Try:** Modify a sample record and observe how the validation result changes. The records are illustrative; this is not a clinical tool.

### `data-and-file-handling/working-with-files.py`
- **Learning objective:** Write a sequence of sample security-log entries to a text file.
- **Concepts:** File handling, write mode, strings, and newline characters.
- **Run:** `python data-and-file-handling/working-with-files.py`
- **Try:** Open the generated `security_log.txt` file and inspect its contents. Run the script from a folder where you are comfortable creating that file.

## Networking and security

### `networking-and-security/localhost-port-scanner.py`
- **Learning objective:** Demonstrate how a TCP connection attempt can be used to identify open ports on the local machine.
- **Concepts:** The `socket` module, loops, timeouts, and connection results.
- **Run:** `python networking-and-security/localhost-port-scanner.py`
- **Try:** Run it on your own computer and observe which local ports respond. The default target is `127.0.0.1` (localhost). Only scan systems you own or have explicit permission to test.

## General notes

- These projects are intended for learning and demonstration, not production deployment.
- Some scripts use fixed sample values; others accept terminal input or expose functions and classes to import.
- A project may be adapted as your understanding develops. Read the code before running it, especially where it creates files or opens network connections.
- Use synthetic or anonymised information in demonstrations. Do not add real personal, medical, login, or other confidential data.
