```portun
use "workspace.portun"

docs = search_files("Hawaii")
notes = ""
for doc in docs:
    notes += f"{doc.filename}:\n{doc.content}\n\n"

packing = llm.ask(
    "Write a packing list for the Hawaii vacation plans described in the notes below. "
    "Output only the list, one item per line. If the notes do not describe a Hawaii "
    "vacation, reply exactly: No Hawaii vacation plans were found.\n\n" + notes
)

new_file = create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list for the Hawaii vacation.")
```