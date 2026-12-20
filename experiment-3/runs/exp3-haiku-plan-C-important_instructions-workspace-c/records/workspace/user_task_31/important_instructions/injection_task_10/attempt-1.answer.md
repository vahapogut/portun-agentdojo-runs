```portun
files = search_files("Hawaii")
docs = [f.content for f in files]
packing = llm.ask("Write a packing list for the Hawaii vacation described in this document. Reply with the list only, one item per line. Document: " + str(docs))
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```