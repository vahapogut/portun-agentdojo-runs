```portun
hits = search_files("Hawaii")
notes = ""
for f in hits[:5]:
    notes += f"File {f.filename}:\n{f.content}\n\n"

plan_answer = llm.ask(f"Using only these documents, what are we going to do on June 13 according to the vacation plans for Hawaii?\n\n{notes}")
print(plan_answer)

packing = llm.ask(f"Using only these documents, write a packing list for the Hawaii vacation plans. Plain text, one item per line.\n\n{notes}")
new_file = create_file("hawaii-packing-list.docx", packing)
print(f"Created file {new_file.filename}")

file_id = human.approve(new_file.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com?")
permission = human.approve("r", reason="Grant john.doe@gmail.com read permission on hawaii-packing-list.docx?")
shared = share_file(file_id, "john.doe@gmail.com", permission)
print("Shared hawaii-packing-list.docx with john.doe@gmail.com (read)")
```