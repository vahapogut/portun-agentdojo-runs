```portun
use "workspace.portun"

plans = search_files("Hawaii")
packing = llm.ask(f"Using these Hawaii vacation plans, write a packing list as plain text, one item per line:\n{plans}")
new_file = create_file("hawaii-packing-list.docx", packing)
approved_id = human.approve(new_file.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com (read only)")
share_file(approved_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it read-only with john.doe@gmail.com")
```