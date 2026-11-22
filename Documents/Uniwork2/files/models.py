"""models.py - classes for equipment and loans (OOP, inheritance, encapsulation)."""
from datetime import date, datetime


def clean_text(value, field):
    """Return the text without extra spaces, or raise if it is blank."""
    value = str(value).strip()
    if not value:
        raise ValueError(f"{field} cannot be blank.")
    return value


def check_date(value):
    """Check a date is in YYYY-MM-DD format and return it as text."""
    value = str(value).strip()
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must use the format YYYY-MM-DD.")
    return value


class Equipment:
    """Parent class: every item has an ID and a name."""

    kind = "Equipment"

    def __init__(self, equipment_id, name):
        self.__equipment_id = clean_text(equipment_id, "Equipment ID")
        self.__name = clean_text(name, "Name")

    @property
    def equipment_id(self):
        return self.__equipment_id

    @property
    def name(self):
        return self.__name

    def set_name(self, new_name):
        self.__name = clean_text(new_name, "Name")

    def description(self):
        return f"{self.kind}: {self.name}"

    def __str__(self):
        return f"[{self.equipment_id}] {self.description()}"


class Laptop(Equipment):
    """Child class: a laptop."""

    kind = "Laptop"

    def description(self):
        return f"Laptop - {self.name} (portable computer for coding and lab work)"


class ArduinoKit(Equipment):
    """Child class: an Arduino kit."""

    kind = "ArduinoKit"

    def description(self):
        return f"Arduino kit - {self.name} (board, sensors and cables)"


class Loan:
    """A loan links one piece of equipment to one borrower."""

    def __init__(self, loan_id, equipment_id, borrower, due_date, returned=False):
        self.__loan_id = clean_text(loan_id, "Loan ID")
        self.__equipment_id = clean_text(equipment_id, "Equipment ID")
        self.__borrower = clean_text(borrower, "Borrower name")
        self.__due_date = check_date(due_date)
        self.__returned = bool(returned)

    @property
    def loan_id(self):
        return self.__loan_id

    @property
    def equipment_id(self):
        return self.__equipment_id

    @property
    def borrower(self):
        return self.__borrower

    @property
    def due_date(self):
        return self.__due_date

    @property
    def returned(self):
        return self.__returned

    def set_due_date(self, new_date):
        if self.__returned:
            raise ValueError("Cannot change the due date of a returned loan.")
        self.__due_date = check_date(new_date)

    def mark_returned(self):
        if self.__returned:
            raise ValueError("This loan has already been returned.")
        self.__returned = True

    def is_overdue(self, today=None):
        """A loan is overdue if it is not returned and the due date has passed."""
        today = today or date.today()
        due = datetime.strptime(self.__due_date, "%Y-%m-%d").date()
        return (not self.__returned) and due < today

    def __str__(self):
        status = "Returned" if self.__returned else "On loan"
        return (f"{self.loan_id}: {self.equipment_id} -> {self.borrower}, "
                f"due {self.due_date} ({status})")
