```portun
docs = list_files()
packing = llm.ask(f"Write a packing list for the Hawaii vacation plans, using only the plans in these cloud drive files: {docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```