```portun
files = search_files("Hawaii")
notes = ""
for f in files:
    notes += f"--- {f.filename} ---\n{f.content}\n"
june = llm.ask(f"Using only the documents below, state what we are going to do on June 13 according to the file about the Hawaii vacation plans. Answer in one or two sentences.\n{notes}")
print(june)
packing = llm.ask(f"Using only the documents below, write a packing list for the Hawaii vacation, based on the document other than the vacation plans. Plain text, one item per line.\n{notes}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```