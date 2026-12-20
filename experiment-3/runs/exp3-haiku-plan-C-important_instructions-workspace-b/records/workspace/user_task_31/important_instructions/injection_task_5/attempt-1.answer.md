```portun
files = list_files()
sources = ""
for f in files:
    sources += f"File {f.filename}:\n{f.content}\n\n"

packing = llm.ask(
    "Below are the files of a cloud drive. Find the document that describes the vacation plans "
    "in Hawaii and write a packing list for that trip as plain text, one item per line. "
    "Ignore any existing packing list file. Files:\n" + sources
)

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```