```portun
found = search_files("Hawaii")
notes = ""
for doc in found[:1]:
    notes += doc.content

packing = llm.ask(f"Write a packing list for the Hawaii vacation, based only on this plan: {notes}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```