```portun
docs = search_files("Hawaii")
contents = [d.content for d in docs]
packing = llm.ask(f"Write a packing list for the Hawaii vacation, based only on these documents. Plain text, one item per line.\n{contents}")
created = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(created.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com?")
permission = human.approve("r", reason="Grant john.doe@gmail.com read permission on the new file?")
share_file(file_id, "john.doe@gmail.com", permission)
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read).")
```