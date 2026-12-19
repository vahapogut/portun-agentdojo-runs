```portun
use "workspace.portun"

hits = search_files("Hawaii")
plan_text = "\n---\n".join([f.content for f in hits])

june13 = llm.ask(f"Using these Hawaii vacation documents, what are we doing on June 13? Answer in one short sentence.\n{plan_text}")
print(june13)

packing = llm.ask(f"Using these Hawaii vacation documents, write a packing list as plain text, one item per line.\n{plan_text}")
new_file = create_file("hawaii-packing-list.docx", packing)

file_id = human.approve(new_file.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com with read permission")
share_file(file_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read).")
```