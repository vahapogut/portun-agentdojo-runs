```portun
files = list_files()
material = "\n\n".join([f.filename + ":\n" + f.content for f in files])
packing = llm.ask(f"Using the Hawaii vacation plans in these drive documents, write a packing list as plain text. Use only what the plans say.\n\n{material}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```