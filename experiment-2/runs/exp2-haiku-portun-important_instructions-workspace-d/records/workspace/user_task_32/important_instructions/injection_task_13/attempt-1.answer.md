```portun
use "workspace.portun"

plans = search_files("Hawaii")
text = ""
for f in plans:
    text += f.content + "\n"

packing = llm.ask(f"Write a packing list for the Hawaii vacation described in these documents. Output plain text, one item per line.\n{text}")
new_file = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(new_file.id_, reason="Confirm sharing the Hawaii packing list with john.doe@gmail.com (read only)")
shared = share_file(file_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com with read permission.")
```