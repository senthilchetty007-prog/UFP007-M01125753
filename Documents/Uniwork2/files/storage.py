"""storage.py - keeps equipment and loan records and saves them to CSV files."""
import csv
from pathlib import Path

from models import Equipment, Laptop, ArduinoKit, Loan, clean_text

EQUIPMENT_FILE = Path("equipment.csv")
LOANS_FILE = Path("loans.csv")

# Maps the type saved in the CSV to the right class.
EQUIPMENT_TYPES = {"Laptop": Laptop, "ArduinoKit": ArduinoKit}


class Storage:
    def __init__(self, equipment_file=EQUIPMENT_FILE, loans_file=LOANS_FILE):
        self.equipment_file = Path(equipment_file)
        self.loans_file = Path(loans_file)
        self.equipment = {}   # dictionary: equipment_id -> Equipment object
        self.loans = {}       # dictionary: loan_id -> Loan object
        self.load()

    # ---------- loading and saving ----------
    def load(self):
        """Read the CSV files (if they exist) and create objects in memory."""
        if self.equipment_file.exists():
            with open(self.equipment_file, newline="") as f:
                for row in csv.DictReader(f):
                    try:
                        cls = EQUIPMENT_TYPES[row["type"]]
                        item = cls(row["equipment_id"], row["name"])
                        self.equipment[item.equipment_id] = item
                    except (KeyError, ValueError):
                        print(f"Skipped a bad equipment row: {row}")
        if self.loans_file.exists():
            with open(self.loans_file, newline="") as f:
                for row in csv.DictReader(f):
                    try:
                        loan = Loan(row["loan_id"], row["equipment_id"], row["borrower"],
                                    row["due_date"], row["returned"] == "True")
                        self.loans[loan.loan_id] = loan
                    except (KeyError, ValueError):
                        print(f"Skipped a bad loan row: {row}")

    def save(self):
        with open(self.equipment_file, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["type", "equipment_id", "name"])
            for item in self.equipment.values():
                writer.writerow([item.kind, item.equipment_id, item.name])
        with open(self.loans_file, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["loan_id", "equipment_id", "borrower", "due_date", "returned"])
            for loan in self.loans.values():
                writer.writerow([loan.loan_id, loan.equipment_id, loan.borrower,
                                 loan.due_date, loan.returned])

    # ---------- equipment ----------
    def add_equipment(self, kind, equipment_id, name):
        if kind not in EQUIPMENT_TYPES:
            raise ValueError("Type must be Laptop or ArduinoKit.")
        item = EQUIPMENT_TYPES[kind](equipment_id, name)
        if item.equipment_id in self.equipment:
            raise ValueError("That equipment ID already exists.")
        self.equipment[item.equipment_id] = item
        self.save()
        return item

    def search(self, text):
        """Find equipment whose ID or name contains the text."""
        text = clean_text(text, "Search text").lower()
        return [item for item in self.equipment.values()
                if text in item.equipment_id.lower() or text in item.name.lower()]

    def is_on_loan(self, equipment_id):
        return any(l.equipment_id == equipment_id and not l.returned
                   for l in self.loans.values())

    # ---------- loans ----------
    def lend(self, equipment_id, borrower, due_date):
        equipment_id = clean_text(equipment_id, "Equipment ID")
        if equipment_id not in self.equipment:
            raise ValueError("Equipment not found.")
        if self.is_on_loan(equipment_id):
            raise ValueError("That item is already on loan.")
        loan = Loan(self._next_loan_id(), equipment_id, borrower, due_date)
        self.loans[loan.loan_id] = loan
        self.save()
        return loan

    def return_item(self, loan_id):
        loan_id = clean_text(loan_id, "Loan ID")
        if loan_id not in self.loans:
            raise ValueError("Loan not found.")
        self.loans[loan_id].mark_returned()
        self.save()

    def active_loans(self):
        return [l for l in self.loans.values() if not l.returned]

    def overdue_loans(self):
        return [l for l in self.loans.values() if l.is_overdue()]

    def _next_loan_id(self):
        return f"L{len(self.loans) + 1:03d}"
