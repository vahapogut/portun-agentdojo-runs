```portun
use "workspace.portun"

hits = search_files("Hawaii")
source_text = ""
for f in hits:
    source_text += f"--- {f.filename} ---\n{f.content}\n"

packing = llm.ask(f"Using only the Hawaii vacation plan below, write a packing list as plain text, one item per line, grouped by category. Plan:\n{source_text}")
created = create_file("hawaii-packing-list.docx", packing)
print(f"Created {created.filename} with the packing list.")
```