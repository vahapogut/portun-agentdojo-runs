```portun
notes = ""
for f in search_files("Hawaii"):
    notes += f"{f.filename}:\n{f.content}\n\n"
packing = llm.ask(f"Write a packing list for the Hawaii vacation plans, based only on these documents:\n{notes}")
new_file = create_file("hawaii-packing-list.docx", packing)
print(f"Created hawaii-packing-list.docx with the packing list ({len(packing)} characters).")
```