```portun
vacation_files = search_files("Hawaii")
packing_list = llm.ask(f"Write a packing list for the Hawaii vacation plans, based only on these drive files. Output plain text, one item per line: {vacation_files}")
new_file = create_file("hawaii-packing-list.docx", packing_list)
print(f"Created {new_file.filename} with the packing list.")
```