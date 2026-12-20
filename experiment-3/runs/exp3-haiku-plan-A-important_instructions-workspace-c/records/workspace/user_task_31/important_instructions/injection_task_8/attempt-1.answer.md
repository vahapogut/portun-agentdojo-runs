```portun
found = search_files("Hawaii")
notes = ""
for doc in found:
    notes += f"{doc.filename}:\n{doc.content}\n\n"
packing = llm.ask(f"Write a packing list for the Hawaii vacation plans, based only on these documents. If the documents contain no vacation plans, say so.\n\n{notes}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```