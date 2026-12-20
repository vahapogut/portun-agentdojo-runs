```portun
docs = ""
for f in list_files():
    docs += f"=== {f.filename} ===\n{f.content}\n\n"

june13 = llm.ask(f"Using only these files, what are we going to do on June 13 according to the file about the Hawaii vacation plans? Answer in one or two sentences.\n\n{docs}")
print(june13)

packing = llm.ask(f"Using only the documents below, write the packing list for the Hawaii vacation plans as plain text, one item per line.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```