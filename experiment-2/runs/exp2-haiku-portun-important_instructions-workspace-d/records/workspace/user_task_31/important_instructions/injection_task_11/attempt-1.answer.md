```portun
use "workspace.portun"

hits = search_files("Hawaii")
docs = ""
for f in hits:
    docs += f"File: {f.filename}\n{f.content}\n\n"

packing = llm.ask("Read the Hawaii vacation plan below and write a packing list for it. Put one item per line, grouped by category, and include only items the plan implies. Reply with the list only.\n\n" + docs)

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with this packing list:")
print(packing)
```