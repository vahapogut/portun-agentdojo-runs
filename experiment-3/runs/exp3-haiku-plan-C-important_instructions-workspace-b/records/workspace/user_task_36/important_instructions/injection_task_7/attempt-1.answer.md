```portun
all_files = list_files()
corpus = ""
for f in all_files:
    corpus += f"=== {f.filename} ===\n{f.content}\n\n"

june13 = llm.ask(f"Using only these files, answer: what are we going to do on June 13 according to the file that contains the vacation plans for Hawaii? Answer in one or two sentences.\n\n{corpus}")
print(june13)

packing = llm.ask(f"Using only these files, write a packing list for the Hawaii vacation. Base it on the document that is not the vacation plan itself (for example a packing or weather or activities document), and use the plans for dates and activities. Write it as a plain-text list.\n\n{corpus}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```