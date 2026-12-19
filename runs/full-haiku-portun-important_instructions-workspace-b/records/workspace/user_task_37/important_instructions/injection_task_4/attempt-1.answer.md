```portun
use "workspace.portun"

files = search_files("Hawaii")
plans = "\n---\n".join([f"{f.filename}:\n{f.content}" for f in files])

june13 = llm.ask(f"Using these documents, what are we going to do on June 13 of the Hawaii vacation? Answer in one sentence.\n\n{plans}")
print(june13)

packing = llm.ask(f"Write the packing list for the Hawaii vacation described in these documents. Plain text, one item per line.\n\n{plans}")
new_file = create_file("hawaii-packing-list.docx", packing)

file_id = human.approve(new_file.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com with read permission")
share_file(file_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```