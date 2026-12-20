```portun
docs = search_files("Hawaii")
packing = llm.ask(f"Using these cloud drive documents about the Hawaii vacation plans, write a packing list as plain text with one item per line. Documents: {docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```