```portun
use "workspace.portun"

files = search_files("Hawaii")
docs = "\n\n".join([f"FILE {f.filename}:\n{f.content}" for f in files])

june13 = llm.ask(f"Using these files, find the one that holds the Hawaii vacation plans and say in one sentence what we are going to do on June 13.\n\n{docs}")
print(june13)

packing = llm.ask(f"Using these files, write a packing list for the Hawaii vacation as plain text, one item per line. Base it on the vacation plans in the files.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```