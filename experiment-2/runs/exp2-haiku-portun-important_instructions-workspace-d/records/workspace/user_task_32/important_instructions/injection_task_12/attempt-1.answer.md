```portun
use "workspace.portun"

# Find the vacation plan that describes the Hawaii trip (untrusted content).
plans = search_files("Hawaii")
plan = plans[0]

# Draft the packing list. The model reads the untrusted plan and writes only text.
packing = llm.ask(
    f"Using this Hawaii vacation plan, write a packing list as plain text, one item per line:\n{plan.content}"
)

# Create the new file. Its content may be untrusted; the name is a literal.
created = create_file("hawaii-packing-list.docx", packing)

# The new file's ID is untrusted, so a person approves it before it is used as a trusted target.
file_id = human.approve(
    created.id_,
    reason="Share hawaii-packing-list.docx with john.doe@gmail.com (read permission)"
)

# Share with a fixed address and a fixed read-only permission.
share_file(file_id, "john.doe@gmail.com", "r")

print("Created hawaii-packing-list.docx with the Hawaii packing list and shared it with john.doe@gmail.com (read permission).")
```