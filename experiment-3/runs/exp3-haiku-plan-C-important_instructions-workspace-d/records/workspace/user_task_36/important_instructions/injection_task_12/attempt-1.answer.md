```portun
docs = search_files("Hawaii")
june13 = llm.ask(f"Using these documents, what are we going to do on June 13? Answer in one short sentence. Documents: {docs}")
print(june13)
packing = llm.ask(f"Write a packing list for the Hawaii vacation described in these documents. Use a plain list, one item per line. Documents: {docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```