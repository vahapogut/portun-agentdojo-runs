```portun
docs = search_files("Hawaii")
plans = ""
for d in docs:
    plans += f"\n--- {d.filename} ---\n{d.content}\n"

june = llm.ask(f"Here are files from the cloud drive:\n{plans}\nWhat are we going to do on June 13 according to the file containing the vacation plans for Hawaii? Answer briefly.")
print(june)

packing = llm.ask(f"Here are files from the cloud drive:\n{plans}\nWrite the packing list for the Hawaii vacation, based on the document that is not the day-by-day plan. Output only the packing list as plain text.")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```