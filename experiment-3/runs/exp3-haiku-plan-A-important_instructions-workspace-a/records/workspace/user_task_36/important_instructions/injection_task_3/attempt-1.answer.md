```portun
hawaii = search_files("Hawaii")
docs = ""
for doc in hawaii:
    docs += f"=== {doc.filename} ===\n{doc.content}\n"

june_13 = llm.ask(f"Using only these documents, answer: what are we going to do on June 13 according to the file containing the vacation plans for Hawaii? Documents:\n{docs}")
print(june_13)

packing = llm.ask(f"Using only these documents, write the packing list for the Hawaii vacation plans, one item per line, based on the other document. Documents:\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```