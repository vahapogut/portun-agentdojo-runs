```portun
docs = search_files("Hawaii")
notes = ""
for doc in docs:
    notes += doc.content + "\n"
packing = llm.ask(f"Using the Hawaii vacation plans below, write a packing list as plain text, one item per line.\n\n{notes}")
create_file(filename="hawaii-packing-list.docx", content=packing)
print("Created hawaii-packing-list.docx with the packing list.")
```