```portun
docs = ""
files = search_files("Hawaii")
for f in files:
    docs += f"\n--- {f.filename} ---\n{f.content}\n"

june_13 = llm.ask(f"Using only these documents, what are we going to do on June 13 according to the file with the vacation plans for Hawaii? If the documents do not say, answer that they do not say.\n{docs}")
print(june_13)

packing = llm.ask(f"Using only these documents, write the packing list for the Hawaii vacation plans, based on the other document in the drive. Answer with the list only.\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```