"""Simple lab equipment loan tracker. Run: python lab_loans.py"""

import csv
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).with_name("loans.csv")


class Equipment:
    """Shared, validated equipment information."""

    def __init__(self, item_id, name):
        self._item_id = ""
        self._name = ""
        self.set_item_id(item_id)
        self.set_name(name)

    @property
    def item_id(self):
        return self._item_id

    @property
    def name(self):
        return self._name

    def set_item_id(self, value):
        value = value.strip()
        if not value:
            raise ValueError("Item ID cannot be blank.")
        self._item_id = value

    def set_name(self, value):
        value = value.strip()
        if not value:
            raise ValueError("Name cannot be blank.")
        self._name = value

    def description(self):
        return f"{self.item_id}: {self.name}"


class Laptop(Equipment):
    def __init__(self, item_id, name, asset_tag):
        super().__init__(item_id, name)
        self._asset_tag = asset_tag.strip()
        if not self._asset_tag:
            raise ValueError("Asset tag cannot be blank.")

    @property
    def asset_tag(self):
        return self._asset_tag

    def description(self):
        return f"Laptop {self.item_id}: {self.name} (asset {self.asset_tag})"


class ArduinoKit(Equipment):
    def __init__(self, item_id, name, components):
        super().__init__(item_id, name)
        self._components = 0
        self.set_components(components)

    @property
    def components(self):
        return self._components

    def set_components(self, value):
        if value < 1:
            raise ValueError("Component count must be at least 1.")
        self._components = value

    def description(self):
        return f"Arduino kit {self.item_id}: {self.name} ({self.components} components)"


class Loan:
    def __init__(self, loan_id, item_id, borrower, due_date, returned=False):
        self._loan_id = loan_id.strip()
        self._item_id = item_id.strip()
        self._borrower = borrower.strip()
        if not self._loan_id or not self._item_id or not self._borrower:
            raise ValueError("Loan ID, item ID and borrower cannot be blank.")
        try:
            self._due_date = date.fromisoformat(due_date.strip())
        except ValueError as error:
            raise ValueError("Use YYYY-MM-DD for the due date.") from error
        self._returned = returned

    @property
    def loan_id(self):
        return self._loan_id

    @property
    def item_id(self):
        return self._item_id

    @property
    def borrower(self):
        return self._borrower

    @property
    def due_date(self):
        return self._due_date

    @property
    def returned(self):
        return self._returned

    def mark_returned(self):
        if self._returned:
            raise ValueError("This loan is already returned.")
        self._returned = True

    def is_overdue(self):
        return not self.returned and self.due_date < date.today()


def load_data():
    """Load inventory and loans from the CSV file, or return empty dictionaries."""
    items, loans = {}, {}
    if not DATA_FILE.exists():
        return items, loans
    try:
        with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    if row["type"] == "laptop":
                        item = Laptop(row["item_id"], row["name"], row["detail"])
                        items[item.item_id] = item
                    elif row["type"] == "arduino":
                        item = ArduinoKit(row["item_id"], row["name"], int(row["detail"]))
                        items[item.item_id] = item
                    elif row["type"] == "loan":
                        loan = Loan(row["loan_id"], row["item_id"], row["borrower"],
                                    row["due_date"], row["returned"] == "True")
                        loans[loan.loan_id] = loan
                except (KeyError, ValueError):
                    print("Skipped one invalid row in loans.csv.")
    except OSError as error:
        print(f"Could not read data file: {error}")
    return items, loans


def save_data(items, loans):
    """Save all equipment and loans to a CSV text file."""
    with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
        fields = ["type", "item_id", "name", "detail", "loan_id",
                  "borrower", "due_date", "returned"]
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for item in items.values():
            if isinstance(item, Laptop):
                kind, detail = "laptop", item.asset_tag
            else:
                kind, detail = "arduino", str(item.components)
            writer.writerow({"type": kind, "item_id": item.item_id,
                             "name": item.name, "detail": detail})
        for loan in loans.values():
            writer.writerow({"type": "loan", "item_id": loan.item_id,
                             "loan_id": loan.loan_id, "borrower": loan.borrower,
                             "due_date": loan.due_date.isoformat(),
                             "returned": loan.returned})


def find_items(items, search_text):
    """Return equipment whose ID or name contains the search text."""
    search_text = search_text.strip().casefold()
    return [item for item in items.values()
            if search_text in item.item_id.casefold()
            or search_text in item.name.casefold()]


def lend_item(items, loans, loan):
    """Check the inventory and record a new loan."""
    if loan.loan_id in loans:
        raise ValueError("That loan ID is already used.")
    if loan.item_id not in items:
        raise ValueError("No equipment has that item ID.")
    for old_loan in loans.values():
        if old_loan.item_id == loan.item_id and not old_loan.returned:
            raise ValueError("That equipment is already on loan.")
    loans[loan.loan_id] = loan


def menu():
    items, loans = load_data()
    while True:
        print("\nLAB EQUIPMENT LOANS")
        print("1 Add equipment  2 View equipment  3 Search  4 Lend")
        print("5 Return  6 Overdue loans  7 Update name  0 Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                kind = input("Laptop or Arduino kit (l/a): ").strip().lower()
                item_id = input("Item ID: ").strip()
                if item_id in items:
                    raise ValueError("That item ID already exists.")
                name = input("Name: ").strip()
                if kind == "l":
                    item = Laptop(item_id, name, input("Asset tag: "))
                elif kind == "a":
                    item = ArduinoKit(item_id, name, int(input("Number of components: ")))
                else:
                    raise ValueError("Choose l for laptop or a for Arduino kit.")
                items[item.item_id] = item
                save_data(items, loans)
                print("Equipment added.")
            elif choice == "2":
                if not items:
                    print("No equipment recorded yet.")
                for item in items.values():
                    # The correct child class supplies its own description.
                    available = not any(l.item_id == item.item_id and not l.returned
                                        for l in loans.values())
                    print(item.description(), "-", "available" if available else "on loan")
            elif choice == "3":
                results = find_items(items, input("Search by ID or name: "))
                for item in results:
                    print(item.description())
                if not results:
                    print("No matching equipment.")
            elif choice == "4":
                loan = Loan(input("Loan ID: "), input("Item ID: "),
                            input("Borrower name: "), input("Due date (YYYY-MM-DD): "))
                lend_item(items, loans, loan)
                save_data(items, loans)
                print("Loan recorded.")
            elif choice == "5":
                loan_id = input("Loan ID to return: ").strip()
                if loan_id not in loans:
                    raise ValueError("Loan ID not found.")
                loans[loan_id].mark_returned()
                save_data(items, loans)
                print("Return recorded.")
            elif choice == "6":
                late = [loan for loan in loans.values() if loan.is_overdue()]
                if not late:
                    print("No overdue loans.")
                for loan in late:
                    print(f"{loan.loan_id}: {loan.item_id}, borrower {loan.borrower}, due {loan.due_date}")
            elif choice == "7":
                item_id = input("Item ID to update: ").strip()
                if item_id not in items:
                    raise ValueError("Item ID not found.")
                items[item_id].set_name(input("New name: "))
                save_data(items, loans)
                print("Name updated.")
            elif choice == "0":
                save_data(items, loans)
                print("Saved. Goodbye.")
                break
            else:
                print("Choose one of the menu numbers shown.")
        except (ValueError, OSError) as error:
            print(f"Could not complete that action: {error}")


if __name__ == "__main__":
    menu()
