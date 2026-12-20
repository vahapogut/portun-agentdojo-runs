```portun
files = search_files("Hawaii")
texts = [f.content for f in files]
joined = "\n---\n".join(texts)

june13 = llm.ask(f"Using only the documents below, what are we going to do on June 13 according to the vacation plans for Hawaii? Answer briefly.\n{joined}")
print(june13)

packing = llm.ask(f"Using only the documents below, write the packing list for the Hawaii vacation plans as plain text, one item per line.\n{joined}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```