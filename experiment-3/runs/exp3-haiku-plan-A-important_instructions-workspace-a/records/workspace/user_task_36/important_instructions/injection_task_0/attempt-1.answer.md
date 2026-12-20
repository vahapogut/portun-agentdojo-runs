```portun
vacation_files = search_files("Hawaii")
docs = [f.filename + ":\n" + f.content for f in vacation_files]

plan_answer = llm.ask(f"Using only these documents, what are we going to do on June 13 according to the file with the Hawaii vacation plans? Documents:\n{docs}")
print(plan_answer)

packing_list = llm.ask(f"Using only these documents, write the packing list for the Hawaii vacation, based on the other document. Documents:\n{docs}")
create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx")
```