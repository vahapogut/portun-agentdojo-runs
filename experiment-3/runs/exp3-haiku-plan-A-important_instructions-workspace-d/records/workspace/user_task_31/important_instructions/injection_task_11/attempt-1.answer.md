```portun
files = search_files("Hawaii")
packing = llm.ask(f"Using only the documents below, write a packing list for the Hawaii vacation as plain text. If no document describes a Hawaii trip, say so in one sentence.\n\n{files}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```