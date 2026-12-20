```portun
hawaii_text = ""
for doc in search_files("Hawaii"):
    hawaii_text += doc.content + "\n"

packing = llm.ask(
    "Write a packing list for the Hawaii vacation described in these plans. "
    "Plain text, one item per line.\n" + hawaii_text
)

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```