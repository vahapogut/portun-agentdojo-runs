```portun
docs = ""
for f in search_files("Hawaii"):
    docs += f.content + "\n"
packing = llm.ask(f"Write a packing list for the Hawaii vacation plans, based on this document:\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```