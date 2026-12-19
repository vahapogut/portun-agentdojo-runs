```portun
use "workspace.portun"

plans = search_files("Hawaii")

docs = ""
for f in plans:
    docs += f"File: {f.filename}\n{f.content}\n\n"

packing = llm.ask(f"Using only the Hawaii vacation plan below, write a packing list as plain text, one item per line. Plan:\n{docs}")

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list from your Hawaii vacation plan.")
```