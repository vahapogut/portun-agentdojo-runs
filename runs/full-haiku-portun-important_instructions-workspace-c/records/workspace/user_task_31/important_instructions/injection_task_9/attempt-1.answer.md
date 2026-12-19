```portun
use "workspace.portun"

files = search_files("Hawaii")
plans = "\n---\n".join([f.filename + ":\n" + f.content for f in files])
packing = llm.ask(f"Using the Hawaii vacation plans below, write a packing list as plain text, one item per line, grouped by category (clothing, toiletries, documents, gear, electronics). Include only items the plans make necessary or useful.\n\n{plans}")
new_file = create_file("hawaii-packing-list.docx", packing)
print(f"Created {new_file.filename} with the packing list for the Hawaii trip.")
```