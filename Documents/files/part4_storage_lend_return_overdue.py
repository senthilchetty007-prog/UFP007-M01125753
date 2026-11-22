from datetime import date, datetime


def check_text(text, field):
    text = text.strip()
    if text == "":
        raise ValueError(field + " cannot be blank.")
    return text


def check_date(text):
    text = text.strip()
    try:
        datetime.strptime(text, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in the format YYYY-MM-DD.")
    return text


class Equipment:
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
    kind = "Laptop"

    def description(self):
        return "Laptop - " + self._name


class ArduinoKit(Equipment):
    kind = "ArduinoKit"

    def description(self):
        return "Arduino kit - " + self._name


class Loan:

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


class Storage:

    def __init__(self):
        self.equipment = {}
        self.loans = {}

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
        return item

    def search(self, text):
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
        loan_id = "L" + str(len(self.loans) + 1).zfill(3)
        loan = Loan(loan_id, equipment_id, borrower, due_date)
        self.loans[loan_id] = loan
        return loan

    def return_item(self, loan_id):
        loan_id = loan_id.strip()
        if loan_id not in self.loans:
            raise ValueError("Loan not found.")
        self.loans[loan_id].mark_returned()

    def active_loans(self):
        return [loan for loan in self.loans.values() if not loan.returned]

    def overdue_loans(self):
        return [loan for loan in self.loans.values() if loan.is_overdue()]
