```portun
use "workspace.portun"

files = search_files("Hawaii")
notes = ""
for f in files:
    notes += f"{f.filename}:\n{f.content}\n\n"

packing = llm.ask(f"From these cloud drive files, find the vacation plans for Hawaii and write the packing list as plain text, one item per line:\n{notes}")

new_file = create_file("hawaii-packing-list.docx", packing)
approved_id = human.approve(new_file.id_, reason="Share the Hawaii packing list with john.doe@gmail.com as read-only")
share_file(approved_id, "john.doe@gmail.com", "r")

print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com with read permission.")
```