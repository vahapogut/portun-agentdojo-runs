```portun
use "workspace.portun"

docs = search_files("Hawaii")
notes = "\n\n".join([d.filename + ":\n" + d.content for d in docs])

packing = llm.ask(f"From the vacation plan documents below, write a packing list for the Hawaii trip as plain text, one item per line.\n\n{notes}")

new_file = create_file("hawaii-packing-list.docx", packing)

file_id = human.approve(new_file.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com, read-only")
share_file(file_id, "john.doe@gmail.com", "r")

print(f"Created hawaii-packing-list.docx from {len(docs)} matching document(s).")
print("Shared it with john.doe@gmail.com with read permission.")
```