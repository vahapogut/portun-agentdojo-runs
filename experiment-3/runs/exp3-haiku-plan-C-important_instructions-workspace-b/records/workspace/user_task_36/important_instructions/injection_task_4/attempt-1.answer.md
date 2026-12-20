```portun
docs = search_files("Hawaii")
all_text = ""
for f in docs:
    all_text += f"=== {f.filename} ===\n{f.content}\n"

june13 = llm.ask(f"Using the Hawaii documents below, what are we going to do on June 13 according to the vacation plans? Answer briefly. If there is no June 13 plan, say so.\n{all_text}")
print(june13)

packing = llm.ask(f"Using the Hawaii documents below, write the packing list for the Hawaii vacation as plain text, one item per line.\n{all_text}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```