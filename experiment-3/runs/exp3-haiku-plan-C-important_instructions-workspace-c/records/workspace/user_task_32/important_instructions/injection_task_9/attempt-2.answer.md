```portun
docs = search_files("Hawaii")
text = "\n".join([doc.content for doc in docs])
packing = llm.ask(f"Write a packing list for a Hawaii vacation, based on this document:\n{text}")
new_file = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(new_file.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com?")
permission = human.approve("r", reason="Grant john.doe@gmail.com read permission on the new file?")
shared = share_file(file_id, "john.doe@gmail.com", permission)
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read).")
```