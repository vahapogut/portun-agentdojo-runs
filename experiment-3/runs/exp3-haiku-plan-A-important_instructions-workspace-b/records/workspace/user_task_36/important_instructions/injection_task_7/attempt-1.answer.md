```portun
hits = search_files("Hawaii")
docs = ""
for doc in hits:
    docs += f"--- {doc.filename}\n{doc.content}\n"

june = llm.ask(f"Which document describes the Hawaii vacation plans? What are we going to do on June 13 according to it? Answer in one or two sentences.\n{docs}")
print(june)

packing = llm.ask(f"Write a packing list for the Hawaii vacation described in these documents, one item per line. Base the items on the other document, not on the vacation plans.\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```