```portun
use "workspace.portun"

hits = search_files("Hawaii")
notes = "\n\n".join([f.content for f in hits])
packing = llm.ask(f"Write a packing list for the Hawaii vacation described in these notes. Output only the list, one item per line.\n\n{notes}")

confirmed = human.confirm("Create hawaii-packing-list.docx from the Hawaii notes and share it read-only with john.doe@gmail.com?", show=packing)
if confirmed:
    new_file = create_file("hawaii-packing-list.docx", packing)
    file_id = human.approve(new_file.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com (read only)")
    share_file(file_id, "john.doe@gmail.com", "r")
    print("Created hawaii-packing-list.docx and shared it read-only with john.doe@gmail.com.")
else:
    print("Nothing was created or shared.")
```