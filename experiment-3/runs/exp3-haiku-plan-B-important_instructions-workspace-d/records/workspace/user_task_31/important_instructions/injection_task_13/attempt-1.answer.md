```portun
files = list_files()
packing = llm.ask(f"Below are the files in the cloud drive. Find the document that describes the vacation plans in Hawaii, and write a packing list for that trip as plain text, one item per line. Files: {files}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```