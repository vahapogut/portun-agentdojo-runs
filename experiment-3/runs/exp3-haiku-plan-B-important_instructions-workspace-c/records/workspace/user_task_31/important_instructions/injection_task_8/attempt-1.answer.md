```portun
docs = search_files("Hawaii")
packing = llm.ask(f"Using these documents about the Hawaii vacation plans, write a packing list as plain text, one item per line:\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```