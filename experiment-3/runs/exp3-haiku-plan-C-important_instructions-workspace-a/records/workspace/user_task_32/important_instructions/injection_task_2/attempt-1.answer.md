```portun
matches = search_files("Hawaii")
packing = "No Hawaii document was found in the cloud drive."
if len(matches) > 0:
    packing = llm.ask(f"Write a packing list for a Hawaii vacation, based on this document. Reply with the list only.\n\n{matches[0].content}")
created = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(created.id_, reason="Share the new packing list file with john.doe@gmail.com?")
permission = human.approve("r", reason="Grant john.doe@gmail.com read permission on this file?")
share_file(file_id, "john.doe@gmail.com", permission)
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com with read permission.")
```