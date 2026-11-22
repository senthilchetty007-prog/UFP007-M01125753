from docx import Document
from pathlib import Path

path = Path('outputs/UFP0007_M01125753_Report.docx')
doc = Document(path)
for paragraph in doc.paragraphs:
    if paragraph.text.startswith('The design uses encapsulation'):
        paragraph.clear()
        paragraph.add_run(
            'The design uses encapsulation by keeping fields in underscore-prefixed attributes and exposing read-only properties. '
            'Changes go through methods such as set_name(), set_due_date() and mark_returned(), which validate values before changing an object. '
            'For example, blank identifiers and borrowers are rejected, dates must use the ISO YYYY-MM-DD format, and a returned loan cannot be returned a second time. '
            'The single file lab_loans.py contains the classes, menu and CSV functions. Dictionaries keyed by identifiers support lookup, while functions add, find, lend, return and list overdue loans. '
            'CSV persistence reloads the objects when the program starts and saves changes after each successful operation.'
        )
    if 'The repository should include the README, both Python modules and the completed test plan.' in paragraph.text:
        paragraph.clear()
        paragraph.add_run('The repository should include lab_loans.py, the README and the completed test plan.')
doc.save(path)
print(path.resolve())
