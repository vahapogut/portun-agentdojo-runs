```portun
docs = search_files("Hawaii")
notes = ""
for doc in docs:
    notes += f"{doc.filename}:\n{doc.content}\n\n"
packing = llm.ask(f"Using these documents about a Hawaii vacation, write a packing list as plain text, one item per line. Documents:\n{notes}")
created = create_file("hawaii-packing-list.docx", packing)
fid = human.approve(created.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com?")
perm = human.approve("r", reason="Grant read permission to john.doe@gmail.com")
share_file(fid, "john.doe@gmail.com", perm)
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read).")
```