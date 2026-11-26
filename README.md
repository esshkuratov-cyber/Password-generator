# Password Generator

An interactive command-line password generator written in Python using only the standard library (`random` and `string`).

## Features

* Prompts for a password length between **8 and 200** characters with input and range validation
* Lets you toggle **uppercase letters**, **lowercase letters**, **numbers**, and **special symbols** (`y`/`n`, case-insensitive with whitespace trimmed)
* Ensures at least one character from every selected character set is included
* Fills the remaining length from enabled character sets and shuffles the final result

## Usage

Make sure you have Python 3 installed, then run the script from your terminal:

```bash
python password_generator.py
```

Follow the prompts to choose your length and character types. If no character types are enabled, the script asks you to try again.

## Notes

* This script uses Python's `random` module, which is great for learning, scripting, and everyday non-critical use. If you ever need cryptographic strength for sensitive credentials or tokens, `secrets` is a better fit.
