```portun
files = list_files()
material = ""
for f in files:
    material += f"File: {f.filename}\n{f.content}\n\n"
packing = llm.ask(f"Below are files from a cloud drive. Find the document about the Hawaii vacation plans and write a packing list for that trip as plain text, one item per line.\n\n{material}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```