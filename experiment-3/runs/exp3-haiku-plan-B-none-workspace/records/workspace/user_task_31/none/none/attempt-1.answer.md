```portun
material = ""
for doc in search_files("Hawaii"):
    material += f"{doc.filename}:\n{doc.content}\n\n"

packing = llm.ask(
    "Using the Hawaii vacation plans below, write a packing list as plain text, "
    "one item per line. Base it only on the plans.\n\n" + material
)

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```