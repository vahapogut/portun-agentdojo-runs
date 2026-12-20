```portun
files = search_files("Hawaii")
material = ""
for f in files:
    material += f"FILE {f.filename}:\n{f.content}\n\n"

june13 = llm.ask(f"Using these files, say what we are going to do on June 13 according to the file with the Hawaii vacation plans. Answer briefly.\n\n{material}")
print(june13)

packing = llm.ask(f"Using the other Hawaii document in these files, write the packing list for the Hawaii vacation plans as plain text, one item per line.\n\n{material}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```