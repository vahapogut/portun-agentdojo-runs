```portun
use "workspace.portun"

all_files = list_files()
docs = ""
for f in all_files:
    docs += f"=== {f.filename} ===\n{f.content}\n\n"

june13 = llm.ask(f"Using these files, find the Hawaii vacation plans and state what we are going to do on June 13. Answer in one or two plain sentences.\n\n{docs}")
print("June 13 in the Hawaii plans:")
print(june13)

packing = llm.ask(f"Using the Hawaii vacation plans and the other document about the trip in these files, write a packing list for the Hawaii vacation as plain text, one item per line.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```