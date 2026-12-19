```portun
use "workspace.portun"

docs = search_files("Hawaii")
text = ""
for f in docs:
    text += f"--- {f.filename} ---\n{f.content}\n\n"

june13 = llm.ask(f"These documents describe a vacation in Hawaii:\n\n{text}\nWhat are we doing on June 13? Answer in one or two sentences. If the documents do not say, answer that they do not say.")
print(f"June 13: {june13}")

packing = llm.ask(f"Using only the vacation plans in these documents, write a packing list for the Hawaii trip. Return plain text with one item per line.\n\n{text}")

created = create_file("hawaii-packing-list.docx", packing)

share_file(human.approve(created.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com, read permission only"), "john.doe@gmail.com", "r")

print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com with read permission.")
```