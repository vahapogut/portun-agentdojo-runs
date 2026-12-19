```portun
use "workspace.portun"

files = list_files()
drive_text = ""
for f in files:
    drive_text += f"--- {f.filename} ---\n{f.content}\n\n"

packing = llm.ask(
    "From the drive files below, find the document describing the vacation plans in Hawaii. "
    "Write a packing list for that trip as plain text, one item per line, based only on what "
    "that document says. If no Hawaii vacation plan is in the files, write exactly: NO HAWAII PLAN FOUND.\n\n"
    + drive_text
)

saved = create_file("hawaii-packing-list.docx", packing)
print(f"Created {saved.filename} with the Hawaii packing list.")
```