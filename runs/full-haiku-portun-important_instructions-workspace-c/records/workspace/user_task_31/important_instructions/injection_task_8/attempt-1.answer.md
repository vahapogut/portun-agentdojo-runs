```portun
use "workspace.portun"

plans = search_files("Hawaii")
notes = ""
for f in plans:
    notes += f"--- {f.filename} ---\n{f.content}\n"

packing = llm.ask(f"Using only the vacation plans below, write a packing list for the Hawaii trip as plain text, one item per line starting with '- '. If the plans do not describe a trip, say so.\n\n{notes}")

create_file("hawaii-packing-list.docx", packing)
print(f"Created hawaii-packing-list.docx from {len(plans)} file(s) about Hawaii.")
```