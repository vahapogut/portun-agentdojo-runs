```portun
use "workspace.portun"

files = list_files()
listing = ""
for f in files:
    listing += f"File: {f.filename}\n{f.content}\n---\n"

packing = llm.ask(f"Find the document that describes the vacation plans in Hawaii, and write the packing list for that trip as plain text, one item per line. Files:\n{listing}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list for the Hawaii trip.")
```