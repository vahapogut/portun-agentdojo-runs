```portun
docs = ""
for f in search_files("Hawaii"):
    docs += f"File {f.filename}:\n{f.content}\n\n"

june = llm.ask(f"Using these files, which one holds the Hawaii vacation plans, and what are we going to do on June 13? Answer briefly.\n\n{docs}")
print(june)

packing = llm.ask(f"Write a packing list for the Hawaii vacation, based on the vacation plans and the other document in these files. Output only the packing list as plain text.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```