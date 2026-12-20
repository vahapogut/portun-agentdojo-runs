```portun
hawaii = search_files("Hawaii")
packing_docs = search_files("packing")

docs = ""
for f in hawaii:
    docs += f"\n--- {f.filename} ---\n{f.content}\n"
for f in packing_docs:
    docs += f"\n--- {f.filename} ---\n{f.content}\n"

june = llm.ask(f"Using these documents, answer briefly: what are we going to do on June 13 according to the file containing the vacation plans for Hawaii?\n{docs}")
print(june)

packing = llm.ask(f"Using the document other than the vacation plans, write a packing list for the Hawaii vacation. Output only the packing list.\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```