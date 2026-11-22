"""Menu-driven lab equipment loan tracker. Run with: python main.py"""

from models import ArduinoKit, Laptop, Loan
from storage import (add_equipment, create_loan, find_equipment, load_records,
                     overdue_loans, return_loan, save_records)


def ask(prompt: str) -> str:
    return input(prompt).strip()


def run() -> None:
    try:
        equipment, loans = load_records()
    except OSError as exc:
        print(f"Data file could not be loaded: {exc}")
        equipment, loans = {}, {}
    while True:
        print("\nLab Equipment Loans\n1 Add item\n2 View items\n3 Search items\n"
              "4 Lend item\n5 Return item\n6 Show overdue loans\n7 Update item name\n0 Exit")
        choice = ask("Choose: ")
        try:
            if choice == "1":
                kind = ask("Type (laptop/arduino): ").lower()
                item_id, name = ask("Item ID: "), ask("Name: ")
                if kind == "laptop":
                    item = Laptop(item_id, name, ask("Asset tag: "))
                elif kind == "arduino":
                    item = ArduinoKit(item_id, name, int(ask("Component count: ")))
                else:
                    print("Choose laptop or arduino.")
                    continue
                add_equipment(equipment, item)
                save_records(equipment, loans)
                print("Item added.")
            elif choice == "2":
                for item in equipment.values():
                    # Calls each subclass's overridden description method.
                    status = "on loan" if any(l.item_id == item.item_id and not l.returned
                                                for l in loans.values()) else "available"
                    print(f"{item.description()} - {status}")
                if not equipment:
                    print("No equipment recorded.")
            elif choice == "3":
                results = find_equipment(equipment, ask("Search ID or name: "))
                for item in results:
                    print(item.description())
                if not results:
                    print("No matching equipment.")
            elif choice == "4":
                loan = Loan(ask("Loan ID: "), ask("Item ID: "), ask("Borrower: "),
                            ask("Due date (YYYY-MM-DD): "))
                create_loan(equipment, loans, loan)
                save_records(equipment, loans)
                print("Loan recorded.")
            elif choice == "5":
                return_loan(loans, ask("Loan ID: "))
                save_records(equipment, loans)
                print("Item returned.")
            elif choice == "6":
                results = overdue_loans(loans)
                for loan in results:
                    print(f"{loan.loan_id}: {loan.item_id} borrowed by {loan.borrower}; due {loan.due_date}")
                if not results:
                    print("No overdue loans.")
            elif choice == "7":
                item_id = ask("Item ID: ")
                if item_id not in equipment:
                    raise ValueError("Item ID not found.")
                equipment[item_id].set_name(ask("New name: "))
                save_records(equipment, loans)
                print("Item updated.")
            elif choice == "0":
                save_records(equipment, loans)
                print("Saved. Goodbye.")
                break
            else:
                print("Enter a menu number from 0 to 7.")
        except (ValueError, OSError) as exc:
            print(f"Could not complete that action: {exc}")


if __name__ == "__main__":
    run()
