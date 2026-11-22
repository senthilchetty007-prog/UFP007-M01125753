"""Domain classes for the lab equipment loan tracker."""

from datetime import date


class Equipment:
    """Base type for equipment held by the laboratory."""

    def __init__(self, item_id: str, name: str):
        self._item_id = ""
        self._name = ""
        self.set_item_id(item_id)
        self.set_name(name)

    @property
    def item_id(self) -> str:
        return self._item_id

    @property
    def name(self) -> str:
        return self._name

    def set_item_id(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Item ID cannot be empty.")
        self._item_id = value

    def set_name(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Equipment name cannot be empty.")
        self._name = value

    def description(self) -> str:
        return f"{self.item_id}: {self.name}"


class Laptop(Equipment):
    def __init__(self, item_id: str, name: str, asset_tag: str):
        super().__init__(item_id, name)
        self._asset_tag = ""
        self.set_asset_tag(asset_tag)

    @property
    def asset_tag(self) -> str:
        return self._asset_tag

    def set_asset_tag(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Asset tag cannot be empty.")
        self._asset_tag = value

    def description(self) -> str:
        return f"Laptop {self.item_id}: {self.name} (asset {self.asset_tag})"


class ArduinoKit(Equipment):
    def __init__(self, item_id: str, name: str, component_count: int):
        super().__init__(item_id, name)
        self._component_count = 0
        self.set_component_count(component_count)

    @property
    def component_count(self) -> int:
        return self._component_count

    def set_component_count(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise ValueError("Component count must be a positive whole number.")
        self._component_count = value

    def description(self) -> str:
        return (f"Arduino kit {self.item_id}: {self.name} "
                f"({self.component_count} components)")


class Loan:
    """A dated loan that can be returned once."""

    def __init__(self, loan_id: str, item_id: str, borrower: str,
                 due_date: str, returned: bool = False):
        self._loan_id = ""
        self._item_id = ""
        self._borrower = ""
        self._due_date = date.today()
        self._returned = False
        self.set_loan_id(loan_id)
        self.set_item_id(item_id)
        self.set_borrower(borrower)
        self.set_due_date(due_date)
        self._returned = bool(returned)

    @property
    def loan_id(self) -> str:
        return self._loan_id

    @property
    def item_id(self) -> str:
        return self._item_id

    @property
    def borrower(self) -> str:
        return self._borrower

    @property
    def due_date(self) -> date:
        return self._due_date

    @property
    def returned(self) -> bool:
        return self._returned

    def set_loan_id(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Loan ID cannot be empty.")
        self._loan_id = value

    def set_item_id(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Item ID cannot be empty.")
        self._item_id = value

    def set_borrower(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Borrower cannot be empty.")
        self._borrower = value

    def set_due_date(self, value: str) -> None:
        try:
            parsed = date.fromisoformat(value.strip())
        except (ValueError, AttributeError) as exc:
            raise ValueError("Due date must use YYYY-MM-DD.") from exc
        self._due_date = parsed

    def mark_returned(self) -> None:
        if self._returned:
            raise ValueError("This loan is already returned.")
        self._returned = True

    def is_overdue(self, today: date | None = None) -> bool:
        return not self.returned and self.due_date < (today or date.today())
