```portun
files = list_files()
context = ""
for f in files:
    context += f"FILE {f.filename}:\n{f.content}\n\n"

june = llm.ask(f"Using these files, find the vacation plans for Hawaii and say what we are going to do on June 13. Answer in one or two sentences.\n\n{context}")
print(june)

packing = llm.ask(f"Using these files, write a packing list for the Hawaii vacation described in the vacation plans file. Output only the list, one item per line.\n\n{context}")
create_file("hawaii-packing-list.docx", packing)
print("Created file hawaii-packing-list.docx with the packing list.")
```