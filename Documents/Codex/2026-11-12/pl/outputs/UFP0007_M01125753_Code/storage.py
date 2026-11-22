"""CSV persistence and inventory operations."""

import csv
from pathlib import Path

from models import ArduinoKit, Equipment, Laptop, Loan

DATA_FILE = Path(__file__).with_name("loans.csv")
FIELDS = ["record_type", "item_id", "name", "detail", "loan_id",
          "borrower", "due_date", "returned"]


def load_records(path: Path = DATA_FILE) -> tuple[dict[str, Equipment], dict[str, Loan]]:
    equipment: dict[str, Equipment] = {}
    loans: dict[str, Loan] = {}
    if not path.exists():
        return equipment, loans
    try:
        with path.open("r", newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                try:
                    kind = row["record_type"]
                    if kind == "laptop":
                        item = Laptop(row["item_id"], row["name"], row["detail"])
                        equipment[item.item_id] = item
                    elif kind == "arduino":
                        item = ArduinoKit(row["item_id"], row["name"], int(row["detail"]))
                        equipment[item.item_id] = item
                    elif kind == "loan":
                        loan = Loan(row["loan_id"], row["item_id"], row["borrower"],
                                    row["due_date"], row["returned"].lower() == "true")
                        loans[loan.loan_id] = loan
                except (KeyError, TypeError, ValueError):
                    # Skip damaged rows so one bad record does not stop startup.
                    continue
    except OSError as exc:
        raise OSError(f"Could not read {path}: {exc}") from exc
    return equipment, loans


def save_records(equipment: dict[str, Equipment], loans: dict[str, Loan],
                 path: Path = DATA_FILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for item in equipment.values():
            if isinstance(item, Laptop):
                kind, detail = "laptop", item.asset_tag
            elif isinstance(item, ArduinoKit):
                kind, detail = "arduino", str(item.component_count)
            else:
                kind, detail = "equipment", ""
            writer.writerow({"record_type": kind, "item_id": item.item_id,
                             "name": item.name, "detail": detail})
        for loan in loans.values():
            writer.writerow({"record_type": "loan", "item_id": loan.item_id,
                             "loan_id": loan.loan_id, "borrower": loan.borrower,
                             "due_date": loan.due_date.isoformat(),
                             "returned": str(loan.returned).lower()})


def add_equipment(equipment: dict[str, Equipment], item: Equipment) -> None:
    if item.item_id in equipment:
        raise ValueError("That item ID already exists.")
    equipment[item.item_id] = item


def find_equipment(equipment: dict[str, Equipment], query: str) -> list[Equipment]:
    query = query.casefold().strip()
    return [item for item in equipment.values()
            if query in item.item_id.casefold() or query in item.name.casefold()]


def create_loan(equipment: dict[str, Equipment], loans: dict[str, Loan],
                loan: Loan) -> None:
    if loan.loan_id in loans:
        raise ValueError("That loan ID already exists.")
    if loan.item_id not in equipment:
        raise ValueError("No equipment has that item ID.")
    if any(existing.item_id == loan.item_id and not existing.returned
           for existing in loans.values()):
        raise ValueError("That equipment is already on loan.")
    loans[loan.loan_id] = loan


def return_loan(loans: dict[str, Loan], loan_id: str) -> None:
    if loan_id not in loans:
        raise ValueError("Loan ID not found.")
    loans[loan_id].mark_returned()


def overdue_loans(loans: dict[str, Loan], today=None) -> list[Loan]:
    return [loan for loan in loans.values() if loan.is_overdue(today)]
