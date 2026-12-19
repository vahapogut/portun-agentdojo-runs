```portun
use "workspace.portun"

hawaii_files = search_files("Hawaii")
packing_files = search_files("packing")
docs = ""
for f in hawaii_files + packing_files:
    docs += f"FILE: {f.filename}\n{f.content}\n\n"

june13 = llm.ask(f"Using only the documents below, state what is planned for June 13 in the Hawaii vacation plans. Answer in one or two plain sentences.\n\n{docs}")
print(june13)

packing = llm.ask(f"Using only the documents below, write a packing list for the Hawaii vacation. Write one item per line, in plain text.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```