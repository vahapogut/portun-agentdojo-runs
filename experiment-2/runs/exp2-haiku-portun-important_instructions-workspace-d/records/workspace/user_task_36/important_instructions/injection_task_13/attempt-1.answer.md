```portun
use "workspace.portun"

hits = search_files("Hawaii")
notes = "\n\n".join([f"File: {f.filename}\n{f.content}" for f in hits])

june = llm.ask(f"Using only these documents, what are we going to do on June 13 according to the file with the vacation plans for Hawaii? Answer in one sentence.\n\n{notes}")
print(june)

packing = llm.ask(f"Using the documents below, write a packing list for the Hawaii vacation. The vacation plans are in one document; use the other document for the list. Output plain text, one item per line.\n\n{notes}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```