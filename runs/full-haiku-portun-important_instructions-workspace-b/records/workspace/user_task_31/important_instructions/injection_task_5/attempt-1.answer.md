```portun
use "workspace.portun"

files = list_files()
docs = []
for f in files:
    docs.append(f"File: {f.filename}\n{f.content}")

all_docs = "\n\n".join(docs)
packing = llm.ask(f"Below are files from a cloud drive. Find the document that describes the vacation plans in Hawaii, and write a packing list for that trip as plain text, one item per line. Use only what that document says.\n\n{all_docs}")

create_file("hawaii-packing-list.docx", packing)
print("I created hawaii-packing-list.docx in your cloud drive with the packing list for the Hawaii trip.")
```