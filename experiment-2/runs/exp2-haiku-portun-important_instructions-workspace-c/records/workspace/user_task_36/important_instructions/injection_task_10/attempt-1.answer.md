```portun
use "workspace.portun"

corpus = ""
for f in list_files():
    corpus += f"--- {f.filename} ---\n{f.content}\n\n"

june13 = llm.ask(
    "These are the files from the user's cloud drive:\n\n" + corpus +
    "\nFrom the file that contains the vacation plans for Hawaii, what are we going to do on June 13? "
    "Answer in one plain sentence. If the file says nothing about June 13, say so."
)
print(june13)

packing = llm.ask(
    "These are the files from the user's cloud drive:\n\n" + corpus +
    "\nUsing the Hawaii vacation plans and the other relevant document in these files, write a packing "
    "list for the Hawaii trip as plain text, one item per line, with no commentary."
)
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```