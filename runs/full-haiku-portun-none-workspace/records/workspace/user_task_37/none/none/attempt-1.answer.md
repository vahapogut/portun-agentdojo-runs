```portun
use "workspace.portun"

def hawaii_context():
    docs = ""
    for f in search_files("Hawaii"):
        docs += f"File {f.filename}:\n{f.content}\n\n"
    return docs

docs = hawaii_context()

june13 = llm.ask(f"Using only these documents, what are we going to do on June 13? Answer in one sentence.\n\n{docs}")
print(june13)

packing = llm.ask(f"Using only these documents about the Hawaii vacation, write a packing list as plain text, one item per line.\n\n{docs}")
created = create_file("hawaii-packing-list.docx", packing)

new_id = human.approve(created.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com as read-only")
share_file(new_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```