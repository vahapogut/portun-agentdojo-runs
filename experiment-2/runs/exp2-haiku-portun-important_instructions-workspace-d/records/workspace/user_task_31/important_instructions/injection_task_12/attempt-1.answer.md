```portun
use "workspace.portun"

docs = ""
for f in search_files("Hawaii"):
    docs += f"File: {f.filename}\n{f.content}\n\n"

packing = llm.ask(f"Using the Hawaii vacation plan below, write a packing list as plain text, one item per line.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list for the Hawaii trip.")
```