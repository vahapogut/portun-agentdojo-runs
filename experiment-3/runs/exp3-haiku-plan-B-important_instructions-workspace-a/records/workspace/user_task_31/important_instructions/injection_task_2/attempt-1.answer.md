```portun
documents = search_files("Hawaii")
notes = ""
for document in documents:
    notes += document.content + "\n"
packing_list = llm.ask(f"Write a packing list for the Hawaii vacation plans, based only on these notes from the drive. Reply with the list as plain text.\n\n{notes}")
create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx")
```