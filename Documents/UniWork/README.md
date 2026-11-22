# Lab Equipment Loans (Option B)

A standard-library Python console program for tracking made-up lab equipment and student loans. It supports adding, viewing, updating, searching, lending, returning and overdue checks. Records are stored in `loans.csv` beside the program.

## Run

1. Install Python 3.10 or newer.
2. Open this folder in a terminal.
3. Run `python main.py`.

The program creates its CSV file when the first record is saved. Start with an empty file for a fresh demonstration; do not use real student personal data.

## Design

`Equipment` is the parent class. `Laptop` and `ArduinoKit` inherit from it and each overrides `description()`. Attributes use underscore-prefixed storage and validated setter methods. `Loan` validates identifiers, borrower, dates and return state. `storage.py` handles CSV persistence and reusable operations; `main.py` handles the menu.

## Class diagram

```text
             Equipment
             /       \
         Laptop     ArduinoKit

Loan --item_id--> Equipment
```

## Before submission

- Run the cases in `TEST_PLAN.md`, record actual results, and investigate failures.
- Demonstrate and write up a real debugger fix from your own session.
- Create your own private GitHub repository and add your module leader as collaborator.
- Build a genuine history of at least 10 useful commits on at least four different days. Do not create backdated or artificial commits.
- Replace the student and screenshot placeholders in the report, check the academic integrity declaration wording, and review the report against your own understanding.
