```portun
files = search_files("Hawaii")
docs = "\n\n".join([f.filename + "\n" + f.content for f in files])

june13 = llm.ask(f"Using only these documents, what are we going to do on June 13 according to the file with the Hawaii vacation plans? Documents:\n{docs}")
print(june13)

packing = llm.ask(f"Using the document that holds the packing list for the Hawaii vacation (not the vacation plan itself), write the packing list as plain text. Documents:\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```