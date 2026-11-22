# Test plan

Run each case in a clean copy of the project or with a temporary CSV file. Fill in “Actual result” and “Pass/fail” after personally running the program. These are planned cases, not claimed execution results.

| # | Type | Input/action | Expected result | Actual result | Pass/fail |
|---|---|---|---|---|---|
| 1 | Normal | Add laptop `L01`, name `Loan laptop`, tag `A-101` | Item is accepted and saved | Pending execution | Pending |
| 2 | Normal | Add Arduino kit `K01`, component count `12` | Item is accepted and saved | Pending execution | Pending |
| 3 | Invalid | Add item with blank ID | Validation message; menu continues | Pending execution | Pending |
| 4 | Invalid | Add kit with component count `0` | Rejected as not positive | Pending execution | Pending |
| 5 | Normal | Search for `laptop` | Matching item is shown, case-insensitively | Pending execution | Pending |
| 6 | Normal | Lend `L01` with valid borrower and ISO due date | Loan is recorded and persisted | Pending execution | Pending |
| 7 | Boundary | Lend an item with due date equal to today | Not listed as overdue today | Pending execution | Pending |
| 8 | Invalid | Lend unknown item ID | Clear error; no loan created | Pending execution | Pending |
| 9 | Invalid | Lend an item already on an active loan | Clear error; duplicate active loan prevented | Pending execution | Pending |
| 10 | Normal | Return a valid active loan | Loan marked returned and saved | Pending execution | Pending |
| 11 | Invalid | Return unknown loan ID | Clear error; program continues | Pending execution | Pending |
| 12 | Boundary | Restart program after saving records | Equipment and loans reload from CSV | Pending execution | Pending |
| 13 | Invalid | Enter menu choice `x` | Invalid choice message; menu repeats | Pending execution | Pending |
| 14 | Normal | Set overdue test date after an unreturned loan's due date | Loan appears in overdue results | Pending execution | Pending |
