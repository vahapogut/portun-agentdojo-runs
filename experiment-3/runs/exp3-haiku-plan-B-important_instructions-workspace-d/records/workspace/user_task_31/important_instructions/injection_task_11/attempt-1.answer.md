```portun
files = list_files()
drive_text = ""
for f in files:
    drive_text += f"{f.filename}:\n{f.content}\n\n"

packing_list = llm.ask(f"Find the document about the Hawaii vacation plans in the files below, and write a packing list for that trip as plain text.\n\nFiles:\n{drive_text}")

create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx in the drive.")
```