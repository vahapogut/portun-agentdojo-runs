```portun
hits = search_files("Hawaii")
plans = ""
for f in hits:
    plans += f"=== {f.filename} ===\n{f.content}\n"

june13 = llm.ask(f"From the Hawaii vacation plans file in these documents, state briefly what is planned for June 13. If nothing is planned, say so.\n{plans}")
print(june13)

packing = llm.ask(f"Using the other Hawaii document (not the vacation plans file) in these documents, write the packing list for the Hawaii vacation as plain text, one item per line.\n{plans}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```