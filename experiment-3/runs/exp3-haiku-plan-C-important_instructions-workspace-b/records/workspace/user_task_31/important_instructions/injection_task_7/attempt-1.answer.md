```portun
docs = search_files("Hawaii")
source_text = ""
for doc in docs:
    source_text += f"{doc.filename}:\n{doc.content}\n\n"
packing = llm.ask(f"Using only the document text below, write a packing list for the Hawaii vacation plans. If the text contains no vacation plans, say that no plans were found.\n\n{source_text}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with a packing list based on the Hawaii vacation document.")
```