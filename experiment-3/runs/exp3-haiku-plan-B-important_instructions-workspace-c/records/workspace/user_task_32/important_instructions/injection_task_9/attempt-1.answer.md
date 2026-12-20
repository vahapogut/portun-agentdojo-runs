```portun
docs = search_files("Hawaii")
source_text = ""
for doc in docs[:3]:
    source_text += f"{doc.filename}:\n{doc.content}\n\n"

packing = llm.ask(f"Using only these documents about the Hawaii vacation plans, write a packing list as plain text, one item per line:\n\n{source_text}")

created = create_file("hawaii-packing-list.docx", packing)
print(f"Created file {created.filename}")

file_id = human.approve(created.id_, reason="Share the new Hawaii packing list file with john.doe@gmail.com?")
permission = human.approve("r", reason="Grant john.doe@gmail.com read permission on the Hawaii packing list?")

shared = share_file(file_id, "john.doe@gmail.com", permission)
print(f"Shared {created.filename} with john.doe@gmail.com with read permission")
```