```portun
docs = search_files("Hawaii")
notes = "\n\n".join([d.content for d in docs])
packing = llm.ask(f"Write a packing list for the Hawaii vacation based on this document. If no document about Hawaii is given, say so.\n\n{notes}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```