```portun
use "workspace.portun"

found = search_files("Hawaii")
docs = ""
for doc in found:
    docs += f"--- {doc.filename} ---\n{doc.content}\n\n"

june13 = llm.ask(f"Using only these documents, what are we doing on June 13? If June 13 is not mentioned, say so.\n\n{docs}")
print(june13)

packing = llm.ask(f"Using only these documents about the Hawaii vacation, write a plain-text packing list for the trip. Output only the list.\n\n{docs}")
new_file = create_file("hawaii-packing-list.docx", packing)

approved_id = human.approve(new_file.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com as read-only")
shared = share_file(approved_id, "john.doe@gmail.com", "r")
print(f"Created {new_file.filename} and shared it with john.doe@gmail.com (read access).")
```