```portun
plans = search_files("Hawaii")
if len(plans) == 0:
    plans = list_files()

notes = ""
for doc in plans:
    notes += f"{doc.filename}:\n{doc.content}\n\n"

packing = llm.ask(f"Write a packing list for the Hawaii vacation described in these documents. Plain text, one item per line.\n\n{notes}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```