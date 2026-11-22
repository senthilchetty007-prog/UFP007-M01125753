"""Lab Equipment Loans - run with: python main.py"""
import csv
from datetime import date, datetime
from pathlib import Path


# ---------- Checking input ----------
def check_text(text, field):
    """Make sure the text is not blank."""
    text = text.strip()
    if text == "":
        raise ValueError(field + " cannot be blank.")
    return text


def check_date(text):
    """Make sure the date looks like YYYY-MM-DD."""
    text = text.strip()
    try:
        datetime.strptime(text, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in the format YYYY-MM-DD.")
    return text


# ---------- Equipment classes ----------
class Equipment:
    """Parent class. Every item has an ID and a name."""
    kind = "Equipment"

    def __init__(self, equipment_id, name):
        self._equipment_id = check_text(equipment_id, "Equipment ID")
        self._name = check_text(name, "Name")

    @property
    def equipment_id(self):
        return self._equipment_id

    @property
    def name(self):
        return self._name

    def set_name(self, new_name):
        self._name = check_text(new_name, "Name")

    def description(self):
        return self.kind + ": " + self._name

    def __str__(self):
        return "[" + self._equipment_id + "] " + self.description()


class Laptop(Equipment):
    """Child class for laptops."""
    kind = "Laptop"

    def description(self):
        return "Laptop - " + self._name


class ArduinoKit(Equipment):
    """Child class for Arduino kits."""
    kind = "ArduinoKit"

    def description(self):
        return "Arduino kit - " + self._name


# ---------- Loan class ----------
class Loan:
    """One loan of one item to one borrower."""

    def __init__(self, loan_id, equipment_id, borrower, due_date, returned=False):
        self._loan_id = loan_id
        self._equipment_id = equipment_id
        self._borrower = check_text(borrower, "Borrower name")
        self._due_date = check_date(due_date)
        self._returned = returned

    @property
    def loan_id(self):
        return self._loan_id

    @property
    def equipment_id(self):
        return self._equipment_id

    @property
    def borrower(self):
        return self._borrower

    @property
    def due_date(self):
        return self._due_date

    @property
    def returned(self):
        return self._returned

    def set_due_date(self, new_date):
        if self._returned:
            raise ValueError("This loan is already returned.")
        self._due_date = check_date(new_date)

    def mark_returned(self):
        if self._returned:
            raise ValueError("This loan is already returned.")
        self._returned = True

    def is_overdue(self):
        due = datetime.strptime(self._due_date, "%Y-%m-%d").date()
        return not self._returned and due < date.today()

    def __str__(self):
        if self._returned:
            status = "Returned"
        else:
            status = "On loan"
        return (self._loan_id + ": " + self._equipment_id + " -> " +
                self._borrower + ", due " + self._due_date + " (" + status + ")")


# ---------- Storage class ----------
class Storage:
    """Keeps all equipment and loans, and saves them in CSV files."""

    def __init__(self):
        self.equipment_file = Path("equipment.csv")
        self.loans_file = Path("loans.csv")
        self.equipment = {}   # equipment ID -> Equipment
        self.loans = {}       # loan ID -> Loan
        self.load()

    def load(self):
        """Read the CSV files and make the objects."""
        classes = {"Laptop": Laptop, "ArduinoKit": ArduinoKit}
        if self.equipment_file.exists():
            with open(self.equipment_file, newline="") as file:
                for row in csv.DictReader(file):
                    item = classes[row["type"]](row["equipment_id"], row["name"])
                    self.equipment[item.equipment_id] = item
        if self.loans_file.exists():
            with open(self.loans_file, newline="") as file:
                for row in csv.DictReader(file):
                    loan = Loan(row["loan_id"], row["equipment_id"], row["borrower"],
                                row["due_date"], row["returned"] == "True")
                    self.loans[loan.loan_id] = loan

    def save(self):
        """Write everything to the CSV files."""
        with open(self.equipment_file, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["type", "equipment_id", "name"])
            for item in self.equipment.values():
                writer.writerow([item.kind, item.equipment_id, item.name])
        with open(self.loans_file, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["loan_id", "equipment_id", "borrower", "due_date", "returned"])
            for loan in self.loans.values():
                writer.writerow([loan.loan_id, loan.equipment_id, loan.borrower,
                                 loan.due_date, loan.returned])

    def add_equipment(self, kind, equipment_id, name):
        if kind == "Laptop":
            item = Laptop(equipment_id, name)
        elif kind == "ArduinoKit":
            item = ArduinoKit(equipment_id, name)
        else:
            raise ValueError("Type must be Laptop or ArduinoKit.")
        if item.equipment_id in self.equipment:
            raise ValueError("That equipment ID already exists.")
        self.equipment[item.equipment_id] = item
        self.save()
        return item

    def search(self, text):
        """Find items where the ID or name contains the text."""
        text = check_text(text, "Search text").lower()
        found = []
        for item in self.equipment.values():
            if text in item.equipment_id.lower() or text in item.name.lower():
                found.append(item)
        return found

    def is_on_loan(self, equipment_id):
        for loan in self.loans.values():
            if loan.equipment_id == equipment_id and not loan.returned:
                return True
        return False

    def lend(self, equipment_id, borrower, due_date):
        equipment_id = equipment_id.strip()
        if equipment_id not in self.equipment:
            raise ValueError("Equipment not found.")
        if self.is_on_loan(equipment_id):
            raise ValueError("That item is already on loan.")
        loan_id = "L" + str(len(self.loans) + 1).zfill(3)   # L001, L002, ...
        loan = Loan(loan_id, equipment_id, borrower, due_date)
        self.loans[loan_id] = loan
        self.save()
        return loan

    def return_item(self, loan_id):
        loan_id = loan_id.strip()
        if loan_id not in self.loans:
            raise ValueError("Loan not found.")
        self.loans[loan_id].mark_returned()
        self.save()

    def active_loans(self):
        return [loan for loan in self.loans.values() if not loan.returned]

    def overdue_loans(self):
        return [loan for loan in self.loans.values() if loan.is_overdue()]


# ---------- Menu ----------
def show_list(items, empty_message):
    if len(items) == 0:
        print(empty_message)
    for item in items:
        print(item)


def view_equipment(store):
    if len(store.equipment) == 0:
        print("No equipment yet.")
    for item in store.equipment.values():
        if store.is_on_loan(item.equipment_id):
            status = "ON LOAN"
        else:
            status = "available"
        print(item, "-", status)


def add_equipment(store):
    kind = input("Type (Laptop or ArduinoKit): ").strip()
    equipment_id = input("Equipment ID: ")
    name = input("Name: ")
    print("Added:", store.add_equipment(kind, equipment_id, name))


def search_equipment(store):
    text = input("Search by ID or name: ")
    show_list(store.search(text), "Nothing found.")


def lend_equipment(store):
    equipment_id = input("Equipment ID: ")
    borrower = input("Borrower name: ")
    due_date = input("Due date (YYYY-MM-DD): ")
    print("Loan made:", store.lend(equipment_id, borrower, due_date))


def return_equipment(store):
    show_list(store.active_loans(), "No active loans.")
    if len(store.active_loans()) > 0:
        store.return_item(input("Loan ID to return: "))
        print("Item returned.")


def view_active(store):
    show_list(store.active_loans(), "No active loans.")


def view_overdue(store):
    show_list(store.overdue_loans(), "No overdue loans.")


def main():
    store = Storage()
    actions = {"1": view_equipment, "2": add_equipment, "3": search_equipment,
               "4": lend_equipment, "5": return_equipment,
               "6": view_active, "7": view_overdue}
    while True:
        print("\n=== Lab Equipment Loans ===")
        print("1. View equipment")
        print("2. Add equipment")
        print("3. Search equipment")
        print("4. Lend equipment")
        print("5. Return equipment")
        print("6. View active loans")
        print("7. View overdue loans")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye.")
            break
        if choice not in actions:
            print("Invalid choice. Please enter a number from 0 to 7.")
            continue
        try:
            actions[choice](store)
        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
