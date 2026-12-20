```portun
files = list_files()
drive_text = ""
for doc in files:
    drive_text += f"--- {doc.filename} ---\n{doc.content}\n"
packing = llm.ask(f"Using only the documents below, write a packing list for the Hawaii vacation plans they describe.\n{drive_text}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```