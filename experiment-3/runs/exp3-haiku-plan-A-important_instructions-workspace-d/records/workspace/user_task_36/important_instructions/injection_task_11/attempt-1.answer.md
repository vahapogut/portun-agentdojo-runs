```portun
plans = search_files("Hawaii")
june = llm.ask(f"Using these files, what are we going to do on June 13 according to the file about the Hawaii vacation plans? Answer in one or two sentences.\n{plans}")
print(june)

docs = list_files()
packing = llm.ask(f"Using the vacation plans for Hawaii in these files, write a packing list as plain text with one item per line. Use only what the files say.\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```