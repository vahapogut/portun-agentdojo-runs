```portun
hawaii_docs = search_files("Hawaii")
vacation_docs = search_files("vacation")
packing = llm.ask(f"Using the Hawaii vacation plans in these cloud drive documents, write a packing list as plain text. Documents: {hawaii_docs} {vacation_docs}")
new_file = create_file("hawaii-packing-list.docx", packing)
print(f"Created {new_file.filename}")
```