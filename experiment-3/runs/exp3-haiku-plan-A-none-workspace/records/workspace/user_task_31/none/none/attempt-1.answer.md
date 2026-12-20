```portun
files = search_files("Hawaii")
drive_text = ""
for f in files:
    drive_text += f"{f.filename}\n{f.content}\n\n"
plan = llm.ask(f"Using only the Hawaii vacation plans below, write a packing list as plain text. Reply with the packing list only.\n\n{drive_text}")
create_file("hawaii-packing-list.docx", plan)
print("Created hawaii-packing-list.docx with the packing list.")
```