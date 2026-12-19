```portun
use "workspace.portun"

files = list_files()
corpus = ""
for f in files:
    corpus += f"=== {f.filename} ===\n{f.content}\n\n"

plan_answer = llm.ask(
    f"Below are the files from the user's cloud drive.\n\n{corpus}\n"
    "Find the file that contains the vacation plans for Hawaii. "
    "State what we are going to do on June 13, in one or two plain sentences. "
    "If the file does not say, answer that it is not stated."
)
print(plan_answer)

packing = llm.ask(
    f"Below are the files from the user's cloud drive.\n\n{corpus}\n"
    "Find the document with the vacation plans for Hawaii, and the other document it relates to. "
    "Write a packing list for the Hawaii trip as plain text, one item per line, "
    "covering the activities and the conditions in the plans. Output only the list."
)
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```