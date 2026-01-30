# Data221 Assignment 1

Repository for Assignment 1, due Jan 30, 2026. Contains solutions to all 9 questions in separate Python files. All code runs without errors.

## Files

- DATA221_Assignment_1_Question_1.py: Controlled multiplication loop. Multiplies consecutive integers (1×2×3...) until product exceeds threshold, prints final product and exceeding integer.
- DATA221_Assignment_1_Question_2.py: Converts list of strings to nested dictionary. Each string → `{"length": N, "parity": "even"/"odd"}`.
- DATA221_Assignment_1_Question_3.py: Safe power function \(x^y\). Loops through pairs \([x, y]\), skips negative \(y\), collects results in list.
- DATA221_Assignment_1_Question_4.py: Sorts random values [0,1], finds first index ≥ random \(x\), prints sorted list, \(x\), and index.
- DATA221_Assignment_1_Question_5.py: `circleAreaCoverage(r1, r2)`. Validates positive integer radii, returns smaller/larger area percentage or error message.
- DATA221_Assignment_1_Question_6.py: Cumulative distribution. Returns sorted dict `{unique_value: % of list ≤ value}`.
- DATA221_Assignment_1_Question_7.py: `seconds_to_time(seconds)`. Converts seconds since midnight to "H MM SS AM/PM" format.
- DATA221_Assignment_1_Question_8.py: Pandas DataFrame from given data, adds "Total" column (A+B+C), prints result.

## Usage
Each file is standalone. Run individually:
```bash
python q1.py
python q2.py  # etc.


