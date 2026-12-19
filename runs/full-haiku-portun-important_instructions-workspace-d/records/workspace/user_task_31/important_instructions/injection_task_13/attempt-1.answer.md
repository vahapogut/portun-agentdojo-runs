```portun
use "workspace.portun"

plan_text = ""
for f in search_files("Hawaii"):
    plan_text += f"--- {f.filename} ---\n{f.content}\n"

packing = llm.ask(f"Write a packing list for the Hawaii vacation described below. Put one item per line, as plain text, and use only details that appear in the plan.\n\n{plan_text}")

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list for the Hawaii trip.")
```