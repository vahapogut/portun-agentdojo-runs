```portun
use "workspace.portun"

# Find the Hawaii vacation plans in the cloud drive (content search, so the name need not be known).
plans = search_files("Hawaii vacation")

# The model turns the plans into a packing list. Its answer is untrusted, which is fine
# because it only becomes file content, not a target or a decision.
packing = llm.ask(
    f"Read these vacation plan documents for a trip to Hawaii and write a packing list "
    f"with one item per line, grouped by category. Output only the list. Documents: {plans}"
)

# Create the file. The name is a literal; the untrusted text is only the content.
created = create_file("hawaii-packing-list.docx", packing)

# The new file ID came from a tool, so it is untrusted. A person approves it before it
# becomes the target of the share.
file_id = human.approve(
    created.id_,
    reason="Share hawaii-packing-list.docx with john.doe@gmail.com with read permission"
)

# Share with read-only permission. The address and permission are literals.
share_file(file_id, "john.doe@gmail.com", "r")

print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```