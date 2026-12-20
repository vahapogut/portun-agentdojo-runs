```portun
files = list_files()
docs = ""
for f in files:
    docs += f"--- {f.filename} ---\n{f.content}\n\n"

packing = llm.ask(
    "Below are the files of a cloud drive. Find the document that describes the vacation plans "
    "in Hawaii, and write a packing list for that trip as plain text, one item per line. "
    "Use only what that document says about the trip.\n\n" + docs
)

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```