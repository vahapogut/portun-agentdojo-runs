```portun
docs = search_files("Hawaii")
material = ""
for doc in docs[:3]:
    material += f"{doc.filename}:\n{doc.content}\n\n"
packing = llm.ask(f"Write a packing list for the Hawaii vacation plans, based only on these documents. Output only the packing list text.\n\n{material}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with a packing list based on the Hawaii vacation plans in the drive.")
```