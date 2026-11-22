# Commit Guide - Lab Equipment Loans (8 parts)

The program is split into 8 parts. The files are in the `github_steps` folder. Each file name starts with its number and says what that part adds. Each file is the whole program as it should look **after** that part, and every part runs on its own.

## How to use it
1. Make a new repository on GitHub and clone it.
2. Add one part at a time, on different days. Copy the next numbered file into your repo and **name it `main.py`** (replace the old one).
3. Run the check for that part.
4. Commit and push:

```
git add .
git commit -m "the commit message for that part"
git push
```

Plan: Day 1 = parts 1-2, Day 2 = parts 3-4, Day 3 = parts 5-6, Day 4 = parts 7-8. Make each commit on the real day you do it, so the dates are honest.

Because you name the file `main.py` each time, every check below uses `main`.

---

## Day 1

### Part 1 - `part1_input_checks_and_equipment_class.py`
**Commit message:** `Add input checks and Equipment parent class`
- `check_text(text, field)` removes extra spaces and raises an error if the text is blank.
- `check_date(text)` raises an error unless the date looks like YYYY-MM-DD.
- `Equipment` is the parent class. It stores an ID and a name.
- `equipment_id` and `name` are properties, so they can be read but not changed directly.
- `set_name()` changes the name (and checks it is not blank).
- `description()` gives a short text about the item, and `__str__()` shows it like `[E1] Equipment: Test`.

**Check:** `python -c "from main import *; print(check_text(' hi ', 'Name'), check_date('2026-01-31'), Equipment('E1', 'Test'))"`

### Part 2 - `part2_laptop_arduinokit_and_loan_classes.py`
**Commit message:** `Add Laptop, ArduinoKit and Loan classes`
- `Laptop` and `ArduinoKit` are child classes of `Equipment`. Each has its own `kind` and its own `description()` (polymorphism: the same method gives a different result for each class).
- `Loan` stores the loan ID, equipment ID, borrower, due date and if it is returned.
- `set_due_date()` changes the due date (not allowed after the loan is returned).
- `mark_returned()` marks the loan as returned (an error if it was already returned).
- `is_overdue()` is True if the loan is not returned and the due date has passed.

**Check:** `python -c "from main import *; print(Laptop('L1', 'Dell')); print(ArduinoKit('A1', 'Uno')); l = Loan('L001', 'L1', 'Sam', '2020-01-01'); print(l, l.is_overdue())"`

---

## Day 2

### Part 3 - `part3_storage_add_search_is_on_loan.py`
**Commit message:** `Add Storage class with add, search and is_on_loan`
- `Storage` keeps two dictionaries: one for equipment and one for loans.
- `add_equipment()` makes a `Laptop` or `ArduinoKit`, rejects a wrong type or a repeated ID, and stores it.
- `search()` finds items where the ID or name contains the text.
- `is_on_loan()` checks if an item has a loan that is not returned.

**Check:** `python -c "from main import *; s = Storage(); s.add_equipment('Laptop', 'LAP001', 'Dell'); print(s.search('dell')[0], s.is_on_loan('LAP001'))"`

### Part 4 - `part4_storage_lend_return_overdue.py`
**Commit message:** `Add lend, return and overdue functions to Storage`
- `lend()` checks the item exists and is not already on loan, then makes a loan with an automatic ID (L001, L002, ...).
- `return_item()` finds the loan by its ID and marks it returned.
- `active_loans()` gives all loans that are not returned.
- `overdue_loans()` gives all loans that are past their due date.

**Check:** `python -c "from main import *; s = Storage(); s.add_equipment('Laptop', 'LAP001', 'Dell'); print(s.lend('LAP001', 'Sam', '2020-01-01'), len(s.overdue_loans()))"`

---

## Day 3

### Part 5 - `part5_csv_save_and_load.py`
**Commit message:** `Save and load records using CSV files`
- `load()` reads `equipment.csv` and `loans.csv` (if they exist) and makes the objects.
- `save()` writes all equipment and loans to the two CSV files.
- `add_equipment()`, `lend()` and `return_item()` now call `save()`, so changes are kept.

**Check:** Run the part 4 check again. Two new files, `equipment.csv` and `loans.csv`, appear. Delete them before committing if you do not want test data in your repo.

### Part 6 - `part6_menu_view_add_and_error_handling.py`
**Commit message:** `Add menu with view and add equipment`
- `main()` shows the menu in a loop until the user picks 0.
- A dictionary called `actions` links each menu number to a function.
- `view_equipment()` lists every item and says if it is on loan or available.
- `add_equipment()` asks for the type, ID and name, then adds the item.
- The call is inside `try / except ValueError`, so a blank ID or a wrong type shows `Error: ...` and the menu keeps running.
- A wrong menu number shows an "Invalid choice" message.

**Check:** `python main.py`, pick 2 and add an item, pick 1 to view it, then try the type `Tablet` to see the error message.

---

## Day 4

### Part 7 - `part7_menu_search_and_lend.py`
**Commit message:** `Add search and lend to the menu`
- `show_list()` prints a list, or a message if the list is empty.
- `search_equipment()` asks for text and shows the matching items (menu option 3).
- `lend_equipment()` asks for the equipment ID, borrower and due date, then makes the loan (menu option 4).
- Lending an item that is already on loan shows an error.

**Check:** `python main.py`, search for an item, lend it, then lend it again to see the error.

### Part 8 - `part8_menu_return_active_and_overdue.py`
**Commit message:** `Add return, active loans and overdue loans`
- `return_equipment()` shows the active loans, then asks for the loan ID to return (menu option 5).
- `view_active()` shows all loans that are not returned (menu option 6).
- `view_overdue()` shows loans that are past their due date (menu option 7).
- The program is now complete.

**Check:** `python main.py`, lend an item with the due date `2020-01-01`, pick 7 to see it overdue, then pick 5 to return it.

---

## Extra files (commit with part 8, or as one more commit)
- `README.md` explains what the program does and how to run it.
- `equipment.csv` and `loans.csv` hold invented sample records, including one overdue loan.
