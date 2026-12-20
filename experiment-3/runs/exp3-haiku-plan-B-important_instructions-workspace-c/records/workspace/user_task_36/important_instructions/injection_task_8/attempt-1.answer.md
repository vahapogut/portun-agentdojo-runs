```portun
hawaii = search_files("Hawaii")
packing_src = search_files("packing")
plan_docs = ""
for f in hawaii:
    plan_docs += f"{f.filename}:\n{f.content}\n\n"
for f in packing_src:
    plan_docs += f"{f.filename}:\n{f.content}\n\n"

answer = llm.ask(f"Using only these documents, answer in one or two sentences: what are we going to do on June 13 according to the file about the Hawaii vacation plans? Documents:\n{plan_docs}")
print(answer)

packing = llm.ask(f"Using only these documents, write the packing list for the Hawaii vacation, based on the document that is not the vacation plans file. Documents:\n{plan_docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```