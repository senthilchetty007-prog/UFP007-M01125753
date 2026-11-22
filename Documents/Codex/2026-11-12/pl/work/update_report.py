from docx import Document
from pathlib import Path

source = Path('outputs/UFP0007_StudentNumber_Report.docx')
target = Path('outputs/UFP0007_M01125753_Report.docx')
doc = Document(source)
for paragraph in doc.paragraphs:
    if 'Student number: [Enter your student number]' in paragraph.text:
        for run in paragraph.runs:
            if '[Enter your student number]' in run.text:
                run.text = run.text.replace('[Enter your student number]', 'M01125753')
doc.save(target)
source.unlink()
print(target.resolve())
