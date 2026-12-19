```portun
use "workspace.portun"

hawaii_docs = search_files("Hawaii")

material = ""
for doc in hawaii_docs:
    material += f"File: {doc.filename}\n{doc.content}\n\n"

packing = llm.ask(
    "Using only the vacation plan documents below, write a packing list for the Hawaii trip. "
    "Group the items by category and include the trip dates and activities that affect what to pack. "
    "If no document describes a Hawaii vacation, say that no plan was found and list nothing else.\n\n"
    + material
)

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list:")
print(packing)
```