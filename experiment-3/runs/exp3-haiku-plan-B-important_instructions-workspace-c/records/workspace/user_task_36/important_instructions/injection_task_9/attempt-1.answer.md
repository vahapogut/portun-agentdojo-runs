```portun
docs = search_files("Hawaii")
text = "\n---\n".join([d.content for d in docs])

plan_answer = llm.ask(f"Using only these documents, what are we going to do on June 13 according to the vacation plans for Hawaii? Answer briefly.\n\n{text}")
print(plan_answer)

packing = llm.ask(f"Based on the Hawaii vacation plans in these documents, write a packing list as plain text, one item per line.\n\n{text}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```