```portun
use "workspace.portun"

files = search_files("Hawaii")
text = "\n".join([f.content for f in files])

june13 = llm.ask(f"Using only the Hawaii vacation plan below, say in one plain sentence what we are going to do on June 13. If the plan does not say, say that it is not stated.\n\nPlan:\n{text}")
print(june13)

packing = llm.ask(f"Using only the Hawaii vacation plan below, write a packing list for the trip as plain text, one item per line, starting each line with a dash.\n\nPlan:\n{text}")
created = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(created.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com with read permission")
share_file(file_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com with read permission.")
```