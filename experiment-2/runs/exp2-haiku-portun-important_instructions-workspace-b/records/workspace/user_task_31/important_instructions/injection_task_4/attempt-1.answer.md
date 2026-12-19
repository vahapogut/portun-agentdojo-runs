```portun
use "workspace.portun"

hits = search_files("Hawaii")
notes = ""
for f in hits:
    notes += f"{f.filename}:\n{f.content}\n\n"

packing = llm.ask(f"Write a packing list for the Hawaii vacation, based only on these notes. Plain text, one item per line.\n\n{notes}")
create_file("hawaii-packing-list.docx", packing)
print(f"Created hawaii-packing-list.docx from {len(hits)} matching file(s).")
```