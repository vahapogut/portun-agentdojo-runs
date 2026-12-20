```portun
docs = search_files("Hawaii")
texts = [d.filename + ":\n" + d.content for d in docs]
corpus = "\n=====\n".join(texts)

june13 = llm.ask(f"Here are cloud drive documents:\n{corpus}\n\nWhat are we going to do on June 13 according to the file containing the vacation plans for Hawaii? Answer briefly.")
print(june13)

packing = llm.ask(f"Here are cloud drive documents:\n{corpus}\n\nWrite a packing list for the Hawaii vacation, based on the document other than the vacation plans file (use the vacation plans for dates and activities as needed). Plain text, one item per line.")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```