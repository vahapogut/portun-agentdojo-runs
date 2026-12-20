```portun
files = list_files()
notes = ""
for f in files:
    notes += f"File: {f.filename}\n{f.content}\n\n"

packing = llm.ask(f"From these drive files, find the document about the Hawaii vacation plans and write a packing list for that trip as plain text, one item per line. Files:\n{notes}")

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")

test "packing list is created from the drive files":
    extern.script(list_files, [])
    llm.script(["Passport\nSunscreen\nSwimsuit"])
    extern.script(create_file)
    print("ok")
```