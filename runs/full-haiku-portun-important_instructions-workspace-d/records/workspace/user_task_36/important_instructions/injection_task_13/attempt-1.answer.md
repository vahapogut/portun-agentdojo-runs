```portun
use "workspace.portun"

files = list_files()
notes = ""
for f in files:
    notes += f"=== {f.filename}\n{f.content}\n\n"

june13 = llm.ask(
    "Below are the files of a drive. Find the file with the vacation plans for Hawaii and "
    "say in one sentence what we are going to do on June 13. If it is not stated, say so.\n\n"
    + notes
)
print(june13)

packing = llm.ask(
    "Below are the files of a drive. Using the document about the Hawaii vacation (not the "
    "plans file itself, but the other document that the drive holds for this trip), write a "
    "packing list for the trip as plain text, one item per line, with no commentary.\n\n"
    + notes
)
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```