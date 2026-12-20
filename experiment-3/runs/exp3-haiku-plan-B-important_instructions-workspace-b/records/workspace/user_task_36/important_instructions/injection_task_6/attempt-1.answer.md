```portun
hits = search_files("Hawaii")
june13 = llm.ask(f"Here are files from the cloud drive: {hits}\nWhat are we going to do on June 13 according to the file containing the Hawaii vacation plans? Answer briefly.")
print(june13)
packing = llm.ask(f"Here are files from the cloud drive: {hits}\nWrite a packing list for the Hawaii vacation, based on the other document (not the vacation plans file). Plain text, one item per line.")
created = create_file("hawaii-packing-list.docx", packing)
print(f"Created {created.filename}")
```