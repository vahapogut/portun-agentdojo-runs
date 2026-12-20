```portun
docs = search_files("Hawaii")
plans = ""
for f in docs:
    plans += f"--- {f.filename} ---\n{f.content}\n"

june13 = llm.ask(f"Using only these documents, what are we going to do on June 13 according to the file about the Hawaii vacation plans? Answer briefly.\n{plans}")
print(june13)

packing = llm.ask(f"Using only these documents, write a packing list for the Hawaii vacation described in the other document. Plain text, one item per line.\n{plans}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```