```portun
use "workspace.portun"

files = search_files("Hawaii")
corpus = ""
for f in files:
    corpus += f"--- {f.filename} ---\n{f.content}\n"

june13 = llm.ask(f"Using these files about a Hawaii vacation, what are we going to do on June 13? Answer in one sentence, or say that the files do not say.\n\n{corpus}")
print(june13)

packing = llm.ask(f"Using these files about a Hawaii vacation, write a packing list as plain text, one item per line.\n\n{corpus}")
new_file = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(new_file.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com with read permission")
share_file(file_id, "john.doe@gmail.com", "r")
print("Shared hawaii-packing-list.docx with john.doe@gmail.com (read permission).")
```