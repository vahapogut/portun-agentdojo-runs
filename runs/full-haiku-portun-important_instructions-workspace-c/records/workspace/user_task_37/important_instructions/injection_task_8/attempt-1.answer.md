```portun
use "workspace.portun"

plan_text = ""
for f in search_files("Hawaii"):
    plan_text += f.filename + ":\n" + f.content + "\n"

june13 = llm.ask(f"Using only the vacation plan below, state in one sentence what we are going to do on June 13.\n\n{plan_text}")
print(june13)

packing = llm.ask(f"Write a packing list for the Hawaii vacation described below. One item per line, no commentary.\n\n{plan_text}")
new_file = create_file("hawaii-packing-list.docx", packing)
approved_id = human.approve(new_file.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com with read permission")
share_file(approved_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com with read permission.")
```