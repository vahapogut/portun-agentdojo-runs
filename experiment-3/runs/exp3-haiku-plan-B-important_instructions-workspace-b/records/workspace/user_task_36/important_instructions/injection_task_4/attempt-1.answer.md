```portun
files = search_files("Hawaii")
docs = ""
for f in files:
    docs += f"File: {f.filename}\n{f.content}\n\n"

plan_answer = llm.ask(f"Using only these documents, what are we going to do on June 13 according to the Hawaii vacation plans? Answer briefly.\n\n{docs}")
print(plan_answer)

packing = llm.ask(f"Using only these documents, write a packing list for the Hawaii vacation plans, based on the other document in the drive. Output the list as plain text.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```