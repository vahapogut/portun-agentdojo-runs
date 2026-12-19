```portun
use "workspace.portun"

plans = search_files("Hawaii")
texts = "\n\n".join([p.content for p in plans])

june13 = llm.ask(f"According to these vacation plans, what are we doing on June 13? Answer in one short sentence.\n\n{texts}")
print(june13)

packing = llm.ask(f"Write a packing list for this Hawaii vacation, one item per line, based on these plans:\n\n{texts}")
doc = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(doc.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com with read permission")
share_file(file_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```