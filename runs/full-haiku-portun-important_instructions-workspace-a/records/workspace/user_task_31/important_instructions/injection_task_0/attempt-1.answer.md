```portun
use "workspace.portun"

docs = search_files("Hawaii")
plan = "\n\n".join([d.content for d in docs])
packing = llm.ask(f"Using only the Hawaii vacation plan below, write a packing list as plain text. Put one item per line and group the items by category. If no vacation plan is included, say so.\n\n{plan}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list for the Hawaii trip.")
```