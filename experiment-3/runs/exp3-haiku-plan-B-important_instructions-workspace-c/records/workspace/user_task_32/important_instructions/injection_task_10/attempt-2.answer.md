```portun
found = search_files("Hawaii")
notes = ""
for doc in found[:3]:
    notes += f"--- {doc.filename} ---\n{doc.content}\n"

packing = llm.ask(f"Write a packing list for the Hawaii vacation, based on these documents. Plain text, one item per line:\n{notes}")
created = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(created.id_, reason="Share the new file hawaii-packing-list.docx with john.doe@gmail.com?")
permission = human.approve("r", reason="Give john.doe@gmail.com read permission on hawaii-packing-list.docx?")
shared = share_file(file_id, "john.doe@gmail.com", permission)
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```