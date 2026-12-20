```portun
files = list_files()
docs = ""
for f in files:
    docs += f"=== {f.filename} ===\n{f.content}\n\n"

june13 = llm.ask(f"These are the documents from the cloud drive. Find the file with the vacation plans for Hawaii. Answer in one or two sentences: what are we going to do on June 13, according to that file?\n\n{docs}")
print(june13)

packing = llm.ask(f"Using the Hawaii vacation plans and the other document in these files that describes what to pack or bring, write a packing list as plain text, one item per line.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```