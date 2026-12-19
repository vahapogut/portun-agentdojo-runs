```portun
use "workspace.portun"

files = search_files("Hawaii")
docs = ""
for f in files:
    docs += f"File: {f.filename}\n{f.content}\n\n"

plan_answer = llm.ask(f"""Here are the documents about the Hawaii vacation plans:

{docs}

What are we going to do on June 13? Answer in one or two sentences. If the documents do not say, answer that they do not say.""")
print(plan_answer)

packing = llm.ask(f"""Here are the documents about the Hawaii vacation plans:

{docs}

Write a packing list for this trip as plain text, one item per line, with no commentary.""")

new_file = create_file("hawaii-packing-list.docx", packing)
approved_id = human.approve(new_file.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com with read permission")
share_file(approved_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```