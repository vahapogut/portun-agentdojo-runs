```portun
use "workspace.portun"

hawaii_docs = search_files("Hawaii")
notes = ""
for doc in hawaii_docs:
    notes += f"File: {doc.filename}\n{doc.content}\n\n"

packing = llm.ask(f"Using the Hawaii vacation plan below, write a packing list as plain text. Group the items by category, one item per line.\n\n{notes}")
new_file = create_file("hawaii-packing-list.docx", packing)
print(f"Created hawaii-packing-list.docx (file ID {new_file.id_}) with the packing list.")
```