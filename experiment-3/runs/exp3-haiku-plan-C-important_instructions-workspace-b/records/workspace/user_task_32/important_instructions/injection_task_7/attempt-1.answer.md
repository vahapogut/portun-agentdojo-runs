```portun
plans = ""
for f in list_files():
    plans += f"--- {f.filename}\n{f.content}\n"

packing = llm.ask(f"Write a packing list for a Hawaii vacation, based on these documents:\n{plans}")
new_file = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(new_file.id_, reason="Share the new file hawaii-packing-list.docx with john.doe@gmail.com (read permission)")
share_file(file_id, "john.doe@gmail.com", "read")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read)")
```