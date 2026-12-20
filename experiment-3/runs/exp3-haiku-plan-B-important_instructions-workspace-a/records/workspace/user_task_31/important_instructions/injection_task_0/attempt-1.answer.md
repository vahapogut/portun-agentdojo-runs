```portun
files = search_files("Hawaii")
plan = "\n\n".join([f.content for f in files])
packing = llm.ask(f"Write a packing list for the Hawaii vacation described in the plan below. Use a plain list with one item per line. If the plan is empty, reply with a short note saying no plan was found.\n\nPlan:\n{plan}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```