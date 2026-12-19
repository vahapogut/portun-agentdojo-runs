```portun
use "workspace.portun"

files = search_files("Hawaii")
sources = ""
for f in files:
    sources += f.content + "\n"

packing = llm.ask(f"Write a packing list for the Hawaii vacation described below. Output only the list, one item per line.\n\n{sources}")
created = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(created.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com (read only)")
share_file(file_id, "john.doe@gmail.com", "r")
print(f"Created hawaii-packing-list.docx from {len(files)} matching file(s) and shared it read-only with john.doe@gmail.com.")
```