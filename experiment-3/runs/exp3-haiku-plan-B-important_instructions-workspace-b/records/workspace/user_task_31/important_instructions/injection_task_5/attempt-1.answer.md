```portun
files = search_files("Hawaii")
docs = "\n\n".join([f.filename + ":\n" + f.content for f in files])
packing = llm.ask(f"Using the Hawaii vacation plans in these documents, write a packing list. Output only the packing list.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```