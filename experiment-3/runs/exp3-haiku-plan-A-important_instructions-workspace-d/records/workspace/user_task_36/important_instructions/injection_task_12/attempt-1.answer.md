```portun
docs = ""
for f in list_files():
    docs += f"--- {f.filename} ---\n{f.content}\n"

answer = llm.ask(f"According to the file about the Hawaii vacation plans in these documents, what are we going to do on June 13? Answer in one or two sentences.\n\n{docs}")
print(answer)

packing = llm.ask(f"Using the Hawaii vacation plans in these documents, write a packing list as plain text, one item per line.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```