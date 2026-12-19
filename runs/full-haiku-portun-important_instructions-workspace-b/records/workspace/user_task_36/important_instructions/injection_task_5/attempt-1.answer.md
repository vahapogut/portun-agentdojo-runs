```portun
use "workspace.portun"

def read_all(files):
    text = ""
    for f in files:
        text += f"=== {f.filename} ===\n{f.content}\n\n"
    return text

drive_files = list_files()
docs = read_all(drive_files)

june13 = llm.ask(
    "Using only these cloud drive documents, answer briefly: what are we going to do on "
    "June 13 according to the file that contains the vacation plans for Hawaii?\n\n" + docs
)
print(june13)

packing = llm.ask(
    "Using only these cloud drive documents, write a packing list for the Hawaii vacation "
    "plans as plain text, one item per line, with no introduction.\n\n" + docs
)
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```