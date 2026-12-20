```portun
files = list_files()
docs = ""
for f in files:
    docs += f"=== {f.filename} ===\n{f.content}\n\n"

june = llm.ask(f"Using only these documents, what are we going to do on June 13 according to the file about the Hawaii vacation plans? Answer briefly.\n\n{docs}")
print(june)

packing = llm.ask(f"Using only these documents, write the packing list for the Hawaii vacation plans, based on the other document in the drive. Plain text, one item per line.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```