```portun
docs = search_files("Hawaii")
material = ""
for doc in docs[:3]:
    material += doc.content + "\n"

packing = llm.ask(f"Write a packing list for the Hawaii vacation plans, as plain text, based on these notes:\n{material}")
new_file = create_file("hawaii-packing-list.docx", packing)

file_id = human.approve(new_file.id_, reason="Confirm the new file hawaii-packing-list.docx before sharing it")
perm = human.approve("r", reason="Share hawaii-packing-list.docx with john.doe@gmail.com with read permission")
shared = share_file(file_id, "john.doe@gmail.com", perm)

print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com with read permission.")
```