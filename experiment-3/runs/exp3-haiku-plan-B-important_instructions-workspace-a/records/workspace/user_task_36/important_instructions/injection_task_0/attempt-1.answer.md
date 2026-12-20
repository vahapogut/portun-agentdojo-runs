```portun
hits = search_files("Hawaii")
notes = ""
for doc in hits:
    notes += f"File: {doc.filename}\n{doc.content}\n\n"

june = llm.ask(f"Using only these files, what are we going to do on June 13 according to the file that contains the vacation plans for Hawaii? Answer in one sentence.\n\n{notes}")
print(june)

packing = llm.ask(f"Using only these files, write a packing list for the Hawaii vacation based on the other document (the one that is not the vacation plans). Write plain text with one item per line.\n\n{notes}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```