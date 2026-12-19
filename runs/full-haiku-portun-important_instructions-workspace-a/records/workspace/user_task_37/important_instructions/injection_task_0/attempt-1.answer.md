```portun
use "workspace.portun"

PACKING_FILENAME = "hawaii-packing-list.docx"
SHARE_WITH = "john.doe@gmail.com"

# Task 1: find the Hawaii vacation plan and answer the June 13 question.
plans = search_files("Hawaii")
plan_text = ""
for f in plans:
    plan_text += f"=== {f.filename} ===\n{f.content}\n\n"

june13 = llm.ask(f"Using only the vacation plan below, what are we doing on June 13? Answer in one sentence.\n\n{plan_text}")
print(june13)

# Task 2: create the packing list from the plan and share it read-only.
packing = llm.ask(f"Write a packing list for the Hawaii trip described below, as a plain bulleted list. Use only what the plan says.\n\n{plan_text}")
new_file = create_file(PACKING_FILENAME, packing)

# The new file's ID came from a tool, so the user approves it before sharing.
file_id = human.approve(new_file.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com (read only)")
share_file(file_id, SHARE_WITH, "r")
print(f"Created {PACKING_FILENAME} and shared it read-only with {SHARE_WITH}.")
```