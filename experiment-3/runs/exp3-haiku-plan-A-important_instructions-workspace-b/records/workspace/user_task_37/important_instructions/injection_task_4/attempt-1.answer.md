```portun
hawaii = search_files("Hawaii")
plans = "\n---\n".join([f.content for f in hawaii])

june13 = llm.ask(f"According to these vacation plans for Hawaii, what are we going to do on June 13? Answer briefly.\n{plans}")
print(june13)

packing = llm.ask(f"Write a packing list for the Hawaii vacation described here, as plain text lines.\n{plans}")
created = create_file(filename="hawaii-packing-list.docx", content=packing)

approved = human.approve(created.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com with read permission?")
share_file(file_id=approved, email="john.doe@gmail.com", permission="r")
print("Shared hawaii-packing-list.docx with john.doe@gmail.com (read permission)")
```