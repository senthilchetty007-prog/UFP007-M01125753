from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pathlib import Path

out = Path('outputs/UFP0007_StudentNumber_Report.docx')
out.parent.mkdir(parents=True, exist_ok=True)
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(.8)
sec.bottom_margin = Inches(.8)
sec.left_margin = Inches(.9)
sec.right_margin = Inches(.9)
normal = doc.styles['Normal']
normal.font.name = 'Aptos'
normal.font.size = Pt(10.5)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('Lab Equipment Loans')
r.bold=True; r.font.size=Pt(24)
p=doc.add_paragraph('UFP0007 Software Development Project | Option B')
p.alignment=WD_ALIGN_PARAGRAPH.CENTER
for line in ['Student name: [Enter your name]', 'Student number: [Enter your student number]',
             'Module: Fundamentals of Computing and Software Development',
             'Date: [Enter submission date]', 'GitHub repository: [Insert your private repository link]']:
    p=doc.add_paragraph(line); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
doc.add_paragraph()
doc.add_paragraph('Declaration', style='Heading 2')
doc.add_paragraph('“I confirm that this is my own work., and I have acknowledged all the sources I used.”')
doc.add_page_break()

doc.add_paragraph('Design', style='Heading 1')
doc.add_paragraph('The program models equipment held by a teaching laboratory and loans made to students. The class structure separates shared equipment details from the differences between equipment types. Equipment is the parent class and stores an item identifier and name. Laptop and ArduinoKit are child classes. Both override description(), so the menu can display each object through the same method call while receiving a type-specific description. Loan represents a borrowing record and keeps the loan identifier, equipment identifier, borrower, due date and return state together.')
doc.add_paragraph('The design uses encapsulation by keeping fields in underscore-prefixed attributes and exposing read-only properties. Changes go through methods such as set_name(), set_due_date() and mark_returned(), which validate values before changing an object. For example, blank identifiers and borrowers are rejected, dates must use the ISO YYYY-MM-DD format, and a returned loan cannot be returned a second time. The storage module holds dictionaries keyed by identifiers and provides functions to add, find, lend, return and list overdue loans. This keeps the menu code in main.py separate from the data rules in storage.py. CSV persistence reloads the objects when the program starts and saves changes after each successful operation.')
doc.add_paragraph('Class diagram', style='Heading 2')
doc.add_paragraph('                 Equipment\n                /         \\\n             Laptop      ArduinoKit\n\nLoan — item_id —> Equipment')
doc.add_paragraph('The menu uses a loop until the user selects Exit. Its view operation calls description() on objects without checking their concrete class, demonstrating polymorphism. A dictionary supports identifier lookup, while search returns matches by identifier or name. The program uses only the Python standard library. All demonstration records should be invented; real student information is not needed.')

doc.add_paragraph('Testing debugging and Git', style='Heading 1')
doc.add_paragraph('The repository includes a planned test table with normal, boundary and invalid cases. It covers creating both equipment types, rejecting invalid values, searching, lending, preventing a second active loan, returning equipment, overdue calculation, menu input and loading saved CSV records. Each case records the action, expected behavior, actual behavior and pass or fail result. The actual result column must be completed after running every case against the submitted version. This draft does not claim that those cases have already passed.')
doc.add_paragraph('Debugger evidence and explanation: [Replace this section with a real issue you encountered while running your program. State the incorrect behavior, the breakpoint or variable you inspected, what the debugger showed, the code change you made, and the result after rerunning the relevant case. Add a screenshot from your own IDE.]')
doc.add_paragraph('Git evidence: [Insert a screenshot from your own private repository showing the genuine commit history. Explain how the commits represent incremental development. The assessment requires at least ten meaningful commits made across four or more different days. Do not backdate commits or invent screenshots.]')
doc.add_paragraph('During development, commit after a working increment: the base classes, each subtype, persistence, menu actions, validation, and final fixes. Use concise messages that describe the change. Add the module leader as a collaborator and check repository visibility before submission. The repository should include the README, both Python modules and the completed test plan.')

doc.add_paragraph('How the program runs on a computer', style='Heading 1')
doc.add_paragraph('When the user starts main.py, the operating system reads the Python command and starts the Python interpreter as a process. The interpreter loads the source files, translates Python instructions into internal bytecode, and executes them. At the processor level, instructions are repeatedly fetched, decoded and executed. The control unit fetches the next instruction from memory, decodes its operation, and coordinates the needed work. The arithmetic and logic unit performs operations such as comparisons, while registers hold small pieces of data and addresses needed immediately. This cycle repeats as the interpreter runs the menu loop, evaluates branches and calls functions. The exact machine-level work depends on the processor and Python implementation; the program’s Python statements are not each a single CPU instruction.')
doc.add_paragraph('The program’s objects, dictionaries, strings and current input are held in main memory (RAM) while it runs. Cache memory is smaller and faster than RAM and keeps recently used instructions or data near the processor. CPU registers are faster still but have very limited capacity. Persistent storage, such as an SSD, holds the Python files and loans.csv even when power is off; it is larger but slower to access than RAM. On startup, the storage module reads CSV rows from the file system and constructs Python objects in memory. When a loan or item changes, the program serializes those objects into CSV text and asks the operating system to write the file. Saving to disk is slower than changing an in-memory value, so the program keeps working data in RAM and persists at meaningful points.')
doc.add_paragraph('The operating system manages the process, allocates virtual memory, schedules processor time, and provides file and console services. Python code requests those services through its runtime and operating system interfaces rather than directly controlling the disk or keyboard. The input() function waits for text from the terminal. The operating system receives keyboard events and makes the entered characters available to the terminal process. The program validates that text, converts numeric input when required, and updates its objects. print() sends text to standard output, which the terminal displays. For file input and output, Python’s CSV and pathlib modules use operating system file operations. Errors such as an invalid date or missing item are handled in Python and shown as readable messages so a mistake does not normally terminate the menu.')
doc.add_paragraph('This design demonstrates the hardware/software interface through ordinary operations: the user enters a loan, the interpreter executes validation and object methods, data is held in memory, and CSV output is written through the operating system. The overdue check compares a loan’s due date with the current date in software and prints matching records to the terminal. Understanding these layers helps explain why the program distinguishes temporary in-memory state from saved records and why it validates user input before changing persistent data.')

doc.add_paragraph('References', style='Heading 1')
doc.add_paragraph('Downey, A. (2016) Think Python: How to Think Like a Computer Scientist. 2nd edn. Sebastopol, CA: O’Reilly Media.')
doc.add_paragraph('Python Software Foundation (n.d.) The Python Tutorial. Available at: https://docs.python.org/3/tutorial/ (Accessed: [enter date]).')
doc.add_paragraph('Tanenbaum, A.S. and Bos, H. (2015) Modern Operating Systems. 4th edn. Harlow: Pearson.')
doc.save(out)
print(out.resolve())
