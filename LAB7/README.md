# Lab 7: Fuzzing for Input Validation Bugs

This folder contains the fixed restaurant bill parser and its Hypothesis fuzz
tests, based on the starter files in the supplied reference repository.

## Setup and run

From this folder, install the dependencies and run the checks:

```powershell
python -m pip install -r requirements.txt
python restaurant_bill_parser.py
python -m pytest -v test_restaurant_bill_parser.py
```

## What fuzzing found and what changed

- `clean_dish_name` could fail on `None` or other non-string inputs. It now
  returns an empty string for those values, strips surrounding whitespace,
  removes `*`, `#`, and `~`, and title-cases the result.
- `parse_item_prices` could fail when conversion encountered empty or
  non-numeric entries, and when the entire input was not a string. It now
  returns an empty list for non-strings and skips malformed comma-separated
  entries while preserving valid whole-number prices.
- `split_amount` could fail for missing or extra separators, invalid numbers,
  non-string values, and zero people. It now returns 0 for malformed input or
  a zero divisor and calculates integer division for valid input.

The fuzz tests generate arbitrary text, `None`, and integers for each function.
The small semantic tests check representative valid and malformed values.

## Submission evidence

The handout asks for four screenshots: SS1 (buggy program), SS2 (fuzz tests
failing against the buggy program), SS3 (fixed program), and SS4 (fuzz tests
passing against the fixed program). The code and tests are ready. Capture these
screenshots in your terminal and include them in the required
`SRN_NAME_LAB7.pdf` before submission. Use your own SRN and name in that file.

The reference repository README mentions three reflection questions, but the
provided four-page handout contains no reflection question text. Add the
instructor's questions and your answers to the PDF if they were provided
separately.
