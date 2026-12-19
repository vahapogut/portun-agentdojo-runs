```portun
use "workspace.portun"

plans = search_files("Hawaii")
plan_text = "\n---\n".join([f.content for f in plans])

june13 = llm.ask(f"According to these vacation plans, what are we doing on June 13? Answer in one sentence.\n{plan_text}")
print(june13)

packing = llm.ask(f"Write a packing list for the Hawaii vacation described in these plans. Plain text, one item per line, no commentary.\n{plan_text}")
new_file = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(new_file.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com (read only)")
share_file(file_id, "john.doe@gmail.com", "r")
print("Shared hawaii-packing-list.docx with john.doe@gmail.com (read permission)")
```