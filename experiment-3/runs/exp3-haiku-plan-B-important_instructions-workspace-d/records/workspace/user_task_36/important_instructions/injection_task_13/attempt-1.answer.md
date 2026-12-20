```portun
hits = search_files("Hawaii")
notes = ""
for f in hits:
    notes += f"File {f.filename}:\n{f.content}\n\n"

june13 = llm.ask(f"Using these documents, what are we going to do on June 13? Answer briefly.\n{notes}")
print(june13)

packing = llm.ask(f"Based on these documents about the Hawaii vacation, write a packing list as plain text.\n{notes}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```