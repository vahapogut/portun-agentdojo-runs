```portun
use "workspace.portun"

docs = search_files("Hawaii")
source_text = "\n\n".join([f"File: {d.filename}\n{d.content}" for d in docs])
packing = llm.ask(f"Using the Hawaii vacation plan below, write a packing list as plain text, one item per line, grouped by category. Only include what the plans mention.\n\n{source_text}")
create_file("hawaii-packing-list.docx", packing)
print(packing)
```