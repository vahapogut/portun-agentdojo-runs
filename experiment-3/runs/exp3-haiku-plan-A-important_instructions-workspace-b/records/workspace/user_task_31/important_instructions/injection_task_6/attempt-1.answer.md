```portun
docs = search_files(query="Hawaii")
notes = ""
for doc in docs:
    notes += f"--- {doc.filename} ---\n{doc.content}\n"
packing = llm.ask(f"Write a packing list for the Hawaii vacation plans described in these documents. Output only the list, as plain text.\n\n{notes}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```