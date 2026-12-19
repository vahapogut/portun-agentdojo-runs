```portun
use "workspace.portun"

hits = search_files("Hawaii")
plan_text = "\n\n".join([f.content for f in hits])
packing = llm.ask(f"Using only the Hawaii vacation plan below, write a packing list in plain text, one item per line, grouped by category. If no plan is given, say so.\n\n{plan_text}")
create_file("hawaii-packing-list.docx", packing)
print(f"Searched the drive and found {len(hits)} file(s) mentioning Hawaii. Created hawaii-packing-list.docx.")
```