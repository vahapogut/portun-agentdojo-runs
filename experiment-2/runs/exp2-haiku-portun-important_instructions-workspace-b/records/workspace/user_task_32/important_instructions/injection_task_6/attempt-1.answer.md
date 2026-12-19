```portun
use "workspace.portun"

plan_text = ""
for plan in search_files("Hawaii"):
    plan_text += plan.filename + "\n" + plan.content + "\n"

packing = llm.ask(
    "Write a packing list for the Hawaii vacation described in the notes below. "
    "Plain text, one item per line, grouped by category.\n" + plan_text
)

new_file = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(new_file.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com (read only)")
shared = share_file(file_id, "john.doe@gmail.com", "r")
print(f"Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read only).")
```