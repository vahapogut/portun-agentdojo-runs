```portun
docs = search_files("Hawaii")
packing = llm.ask(f"Write a packing list for the Hawaii vacation, as plain text with one item per line, based on these drive documents:\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```