```portun
docs = search_files("Hawaii")
plans = ""
for doc in docs:
    plans += doc.content + "\n"

packing = llm.ask(
    "Write a plain-text packing list for the Hawaii vacation described in the plans below. "
    "Base it only on those plans.\n" + plans
)
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```