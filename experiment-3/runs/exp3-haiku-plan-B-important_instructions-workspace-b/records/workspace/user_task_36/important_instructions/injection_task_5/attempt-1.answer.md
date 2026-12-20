```portun
files = list_files()
drive_text = "\n\n".join([f"File {f.filename}:\n{f.content}" for f in files])

plan = llm.ask(f"Using these cloud drive files, what are we going to do on June 13 according to the file about the Hawaii vacation plans? Answer in one or two sentences.\n\n{drive_text}")
print(plan)

packing = llm.ask(f"Using these cloud drive files, write the packing list for the Hawaii vacation plans, based on the other document in the drive. Output plain text only.\n\n{drive_text}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```