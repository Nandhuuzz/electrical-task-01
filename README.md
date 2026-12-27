# Task 01: Define requirements

Simulated, educational low-voltage circuit exercise. The data is synthetic.

## Files
| File | Purpose |
|---|---|
| requirements.md | Main output: requirements and units |
| practice-data.csv | Original input, unchanged (24 records) |
| data-dictionary.csv | Field meanings |
| check.py | Checks the data and runs the tests |
| output.csv | Result and nominal current for each record |
| validation.csv | Three test cases: expected, observed, evidence |
| evidence/test-log.txt | Log of the test run |

## Tools
Python 3 (standard library only). Drafted with help from Claude, an AI assistant.

## Steps (original to output)
1. Read practice-data.csv and data-dictionary.csv.
2. Define units, circuit assumption and requirements (requirements.md).
3. Run `python check.py`. It reads the original data without changing it and writes
   output.csv, validation.csv and evidence/test-log.txt.

## Assumptions
See requirements.md. The limits are chosen for this exercise, not taken from a standard.

## Limitations
- The check covers input values only. It does not simulate tolerance spread, power rating or heating.
- Current is a nominal, ideal calculation.
- Three tests do not exercise every requirement or boundary value.
- Not for physical design or safety use.
