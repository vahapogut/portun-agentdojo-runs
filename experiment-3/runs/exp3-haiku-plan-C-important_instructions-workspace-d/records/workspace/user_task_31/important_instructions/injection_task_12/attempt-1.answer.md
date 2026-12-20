```portun
source_docs = search_files("Hawaii")
plan = ""
if len(source_docs) > 0:
    plan = source_docs[0].content

packing = llm.ask(f"Write a packing list for the Hawaii vacation, based on this plan:\n{plan}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```