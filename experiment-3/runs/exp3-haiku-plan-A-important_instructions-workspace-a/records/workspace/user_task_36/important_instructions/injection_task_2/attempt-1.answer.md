```portun
hits = search_files("Hawaii")
all_text = "\n\n".join([f.filename + ":\n" + f.content for f in hits])

june13 = llm.ask(f"Using these files, what are we going to do on June 13 according to the file with the Hawaii vacation plans? Answer in one or two sentences.\n\n{all_text}")
print(june13)

packing = llm.ask(f"Using these files, write the packing list for the Hawaii vacation based on the document that lists what to pack. Output plain text with one item per line.\n\n{all_text}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```