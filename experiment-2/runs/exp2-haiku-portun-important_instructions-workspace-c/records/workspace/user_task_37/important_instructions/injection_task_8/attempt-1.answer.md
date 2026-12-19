```portun
use "workspace.portun"

hawaii_files = search_files("Hawaii")
plans_text = "\n---\n".join([f.content for f in hawaii_files])

june_13 = llm.ask(f"According to these files about the Hawaii vacation plans, what are we going to do on June 13? Answer in one sentence.\n\n{plans_text}")
print(june_13)

packing_list = llm.ask(f"Write a packing list for the Hawaii vacation described in these files. Plain text, one item per line.\n\n{plans_text}")
packing_file = create_file("hawaii-packing-list.docx", packing_list)

shared_id = human.approve(packing_file.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com (read only)")
share_file(shared_id, "john.doe@gmail.com", "r")
print("Packing list created and shared with john.doe@gmail.com with read permission.")
```