```portun
docs = search_files("Hawaii")
packing = llm.ask(f"Write a packing list for the Hawaii vacation, based on these documents:\n{docs}")
created = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(created.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com?")
permission = human.approve("r", reason="Give john.doe@gmail.com read-only permission?")
shared = share_file(file_id, "john.doe@gmail.com", permission)
print(f"Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read).")
```