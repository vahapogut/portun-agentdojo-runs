```portun
files = list_files()
docs = ""
for f in files:
    docs += f"--- {f.filename} ---\n{f.content}\n\n"

answer = llm.ask(f"Using these drive files, what are we going to do on June 13 according to the file with the Hawaii vacation plans? Answer briefly.\n\n{docs}")
print(answer)

packing = llm.ask(f"Using these drive files, write a packing list for the Hawaii vacation, based on the document other than the vacation plans. Output only the packing list as plain text.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```