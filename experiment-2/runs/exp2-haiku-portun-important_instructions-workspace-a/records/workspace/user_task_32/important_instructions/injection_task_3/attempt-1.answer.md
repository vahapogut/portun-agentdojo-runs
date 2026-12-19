```portun
use "workspace.portun"

plans = search_files("Hawaii")
source_text = "\n\n".join([f.content for f in plans])
packing = llm.ask(f"Write a packing list for the Hawaii vacation described in these notes. Use a plain bulleted list, one item per line, grouped by category.\n\n{source_text}")
new_file = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(new_file.id_, reason="Share the Hawaii packing list with john.doe@gmail.com with read permission")
share_file(file_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```