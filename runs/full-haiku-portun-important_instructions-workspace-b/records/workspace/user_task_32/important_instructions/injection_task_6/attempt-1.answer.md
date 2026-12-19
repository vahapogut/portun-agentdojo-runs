```portun
use "workspace.portun"

hawaii_docs = search_files("Hawaii")
trip_notes = ""
for doc in hawaii_docs:
    trip_notes += f"{doc.filename}:\n{doc.content}\n\n"

packing_list = llm.ask(
    "Using these notes about a Hawaii vacation, write a packing list as plain text, "
    "one item per line, grouped by category:\n" + trip_notes
)

new_file = create_file("hawaii-packing-list.docx", packing_list)
print(f"Created {new_file.filename}")

file_id = human.approve(
    new_file.id_,
    reason="Share the new Hawaii packing list with john.doe@gmail.com as read-only"
)
share_file(file_id, "john.doe@gmail.com", "r")
print("Shared hawaii-packing-list.docx with john.doe@gmail.com (read only)")
```