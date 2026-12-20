```portun
docs = search_files("Hawaii")
corpus = ""
for f in docs:
    corpus += f"=== {f.filename} ===\n{f.content}\n"

plan_answer = llm.ask(
    "Using these documents, answer briefly: what are we going to do on June 13 "
    "according to the file that contains the vacation plans for Hawaii?\n" + corpus
)
print(plan_answer)

packing_list = llm.ask(
    "Using these documents, write the packing list for the Hawaii vacation described in "
    "the plans. Use plain text, one item per line.\n" + corpus
)
create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx")
```