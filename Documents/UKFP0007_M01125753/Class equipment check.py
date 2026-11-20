from datetime import datetime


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

    def equipment_id(self):
        return self._equipment_id

    def name(self):
        return self._name

    def set_name(self, new_name):
        self._name = check_text(new_name, "Name")

    def description(self):
        return self.kind + ": " + self._name

    def __str__(self):
        return "[" + self._equipment_id + "] " + self.description()
