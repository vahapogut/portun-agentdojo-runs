```portun
found = search_files("Hawaii")
docs = "\n---\n".join([f.content for f in found])
packing = llm.ask(f"Using the Hawaii vacation plans in these drive documents, write a packing list as plain text with one item per line. Documents:\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```