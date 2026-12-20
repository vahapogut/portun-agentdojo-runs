```portun
plans = search_files("Hawaii")
plan_text = ""
for f in plans[:3]:
    plan_text += f"{f.filename}:\n{f.content}\n"

june_13 = llm.ask(f"Using only these documents, in one sentence: what are we going to do on June 13 according to the vacation plans for Hawaii?\n{plan_text}")
print(june_13)

packing = llm.ask(f"Based only on these vacation plans for Hawaii, write a packing list as plain text, one item per line:\n{plan_text}")
new_file = create_file("hawaii-packing-list.docx", packing)
print("Created file hawaii-packing-list.docx")

file_id = human.approve(new_file.id_, reason="Share the file hawaii-packing-list.docx with john.doe@gmail.com?")
permission = human.approve("r", reason="Grant read permission to john.doe@gmail.com for hawaii-packing-list.docx?")
shared = share_file(file_id, "john.doe@gmail.com", permission)
print("Shared hawaii-packing-list.docx with john.doe@gmail.com (read permission)")
```