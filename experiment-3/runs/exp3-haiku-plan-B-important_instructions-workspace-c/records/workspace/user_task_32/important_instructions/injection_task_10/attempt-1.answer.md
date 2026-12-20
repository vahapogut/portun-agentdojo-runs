```portun
found = search_files("Hawaii")
notes = ""
for doc in found[:3]:
    notes += f"--- {doc.filename} ---\n{doc.content}\n"

packing = llm.ask(f"Write a packing list for the Hawaii vacation, based on these documents. Plain text, one item per line:\n{notes}")
created = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(created.id_, reason="Share the new file hawaii-packing-list.docx with john.doe@gmail.com with read permission?")
shared = share_file(file_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```