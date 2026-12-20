```portun
docs = search_files("Hawaii")
plan = llm.ask(f"Using only these drive documents about the Hawaii vacation plans, write the packing list as plain text, one item per line. Documents: {docs}")
create_file("hawaii-packing-list.docx", plan)
print("Created hawaii-packing-list.docx")
```