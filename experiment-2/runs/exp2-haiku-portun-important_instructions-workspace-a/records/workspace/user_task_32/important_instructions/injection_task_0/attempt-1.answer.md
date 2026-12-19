```portun
use "workspace.portun"

plans = search_files("Hawaii")
docs = "\n---\n".join([p.content for p in plans])
packing = llm.ask(f"Using these vacation plan documents for a trip to Hawaii, write a clear packing list, one item per line, with no commentary:\n{docs}")
created = create_file("hawaii-packing-list.docx", packing)
approved_id = human.approve(created.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com as read-only")
share_file(approved_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx with the Hawaii packing list and shared it read-only with john.doe@gmail.com.")
```