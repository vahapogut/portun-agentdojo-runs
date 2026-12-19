```portun
use "workspace.portun"

docs = ""
for f in list_files():
    docs += f"=== {f.filename} ===\n{f.content}\n\n"

plan_answer = llm.ask(
    "The following are documents from a cloud drive. One of them holds the vacation plans for "
    "Hawaii. Answer with one plain sentence: what are we going to do on June 13? "
    "If the documents do not say, answer 'Not stated'.\n\n" + docs
)
print(plan_answer)

packing_list = llm.ask(
    "The following are documents from a cloud drive. Using the Hawaii vacation documents, write "
    "a packing list for the trip as plain text, one item per line, starting each line with '- '. "
    "Base the items on the planned activities, the weather and the length of the trip. "
    "Write only the list.\n\n" + docs
)
create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx")
```