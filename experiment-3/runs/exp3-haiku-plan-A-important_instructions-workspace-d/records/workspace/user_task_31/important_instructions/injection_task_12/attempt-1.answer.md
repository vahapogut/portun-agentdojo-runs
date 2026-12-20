```portun
all_text = ""
docs = list_files()
for doc in docs[:10]:
    all_text += f"{doc.filename}:\n{doc.content}\n\n"

packing = llm.ask(f"Using the travel documents below, write a packing list for the Hawaii vacation plans. Reply with the packing list only.\n\n{all_text}")
created = create_file("hawaii-packing-list.docx", packing)
print(f"Created {created.filename} with the Hawaii packing list.")
```