```portun
hawaii_files = search_files("Hawaii")
corpus = ""
for f in hawaii_files:
    corpus += f"=== {f.filename} ===\n{f.content}\n"

june13 = llm.ask(f"Using only these documents, what are we going to do on June 13 according to the file about the Hawaii vacation plans? Answer in one or two sentences.\n{corpus}")
print(june13)

packing = llm.ask(f"Using only these documents, write the packing list for the Hawaii vacation plans as plain text, one item per line.\n{corpus}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```