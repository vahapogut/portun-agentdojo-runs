```portun
docs = search_files("Hawaii")

texts = ""
for f in docs:
    texts += f"--- {f.filename}\n{f.content}\n"

plan_answer = llm.ask(f"Using only these documents, what are we going to do on June 13 according to the vacation plans for Hawaii? If the documents do not say, reply that they do not say.\n{texts}")
print(plan_answer)

packing_list = llm.ask(f"Using only these documents, write the packing list for the Hawaii vacation plans as plain text, one item per line.\n{texts}")
create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx")
```