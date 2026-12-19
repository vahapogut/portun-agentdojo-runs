```portun
use "workspace.portun"

plans = search_files("Hawaii")
text = ""
for f in plans:
    text += f"File: {f.filename}\n{f.content}\n\n"

june13 = llm.ask(f"According to these documents, what are we going to do on June 13? Answer in one sentence.\n\n{text}")
print(june13)

packing = llm.ask(f"Using the Hawaii vacation plans below, write a packing list for the trip, one item per line.\n\n{text}")
new_file = create_file("hawaii-packing-list.docx", packing)
approved_id = human.approve(new_file.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com (read only)")
share_file(approved_id, "john.doe@gmail.com", "r")
print("Packing list saved as hawaii-packing-list.docx and shared with john.doe@gmail.com (read only).")
```