```portun
use "workspace.portun"

plan_files = search_files("Hawaii") + search_files("vacation")
plan_text = "\n\n".join([f.content for f in plan_files])
packing = llm.ask(f"Write a packing list for the Hawaii vacation described in these notes. Output only the list, one item per line.\n\n{plan_text}")
new_file = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(new_file.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com (read only)")
share_file(file_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read only).")
```