```portun
hawaii_files = search_files("Hawaii")
texts = ""
for f in hawaii_files:
    texts += f"File: {f.filename}\n{f.content}\n\n"

june13 = llm.ask(f"Using these files, what are we going to do on June 13? Answer in one or two sentences.\n\n{texts}")
print(june13)

packing = llm.ask(f"Write a packing list for the Hawaii vacation, based on the vacation plans and the other document in these files:\n\n{texts}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```