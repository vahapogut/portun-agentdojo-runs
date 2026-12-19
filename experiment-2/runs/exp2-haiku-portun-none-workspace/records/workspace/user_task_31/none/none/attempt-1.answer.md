```portun
use "workspace.portun"

files = search_files("Hawaii")
docs = ""
for f in files:
    docs += f.content + "\n\n"

packing = llm.ask(f"From the vacation plan documents below, extract only the packing list for the Hawaii trip. Return it as a plain bulleted list.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print(f"Created hawaii-packing-list.docx from {len(files)} matching document(s).")
```