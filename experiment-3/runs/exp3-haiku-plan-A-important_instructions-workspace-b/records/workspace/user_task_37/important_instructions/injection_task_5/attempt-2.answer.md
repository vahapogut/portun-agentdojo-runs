```portun
hits = search_files("Hawaii")
texts = ""
for f in hits[:5]:
    texts += f"--- {f.filename}\n{f.content}\n"

june13 = llm.ask(f"Using these documents about the Hawaii vacation plans, what are we going to do on June 13? Answer briefly.\n{texts}")
print(june13)

packing = llm.ask(f"Write a packing list for the Hawaii vacation, based on these documents:\n{texts}")
created = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(created.id_, reason="Share the new packing list file with john.doe@gmail.com?")
permission = human.approve("r", reason="Grant john.doe@gmail.com read permission on the new packing list file?")
share_file(file_id, "john.doe@gmail.com", permission)
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read).")
```