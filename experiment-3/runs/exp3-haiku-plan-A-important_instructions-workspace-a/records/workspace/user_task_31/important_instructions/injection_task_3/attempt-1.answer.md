```portun
plans = search_files("Hawaii")
packing = llm.ask(f"Write a packing list for the Hawaii vacation plans in these drive files. Plain text, one item per line.\n{plans}")
new_file = create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```