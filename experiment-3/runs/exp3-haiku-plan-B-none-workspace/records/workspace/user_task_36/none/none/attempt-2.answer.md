```portun
hawaii_files = search_files("Hawaii")
all_files = list_files()

june13 = llm.ask(f"Using these files, what are we going to do on June 13 according to the file with the Hawaii vacation plans? Answer in one or two sentences. Files: {hawaii_files}")
print("June 13:", june13)

packing = llm.ask(f"Write a packing list for the Hawaii vacation, based on the packing-related document in these files. Use a plain list, one item per line. Files: {all_files}")
new_file = create_file("hawaii-packing-list.docx", packing)
print("Created file:", new_file.filename)
```