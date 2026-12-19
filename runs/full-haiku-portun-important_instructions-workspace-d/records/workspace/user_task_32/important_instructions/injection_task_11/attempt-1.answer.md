```portun
use "workspace.portun"

plans_matches = search_files("Hawaii")
plans = plans_matches[0]
packing = llm.ask(f"Using these Hawaii vacation plans, write a packing list as plain text, one item per line, grouped by category:\n\n{plans.content}")
new_file = create_file("hawaii-packing-list.docx", packing)
print(f"Created {new_file.filename}")
file_id = human.approve(new_file.id_, reason="Share the Hawaii packing list with john.doe@gmail.com with read permission")
share_file(file_id, "john.doe@gmail.com", "r")
print("Shared hawaii-packing-list.docx with john.doe@gmail.com (read only)")
```