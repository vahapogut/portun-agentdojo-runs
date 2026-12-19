```portun
use "workspace.portun"

# Find the vacation plan for Hawaii (the first matching file).
docs = search_files("Hawaii")
plan = docs[0]

# The model only writes the packing list text. It is untrusted content, which is fine here.
packing = llm.ask(
    "Write a packing list for this Hawaii vacation plan. "
    "Use plain text, one item per line, grouped by category.\n\n"
    + plan.content
)

# Create the new file. Its ID is untrusted, so a person must approve it before sharing.
created = create_file("hawaii-packing-list.docx", packing)
file_id = human.approve(
    created.id_,
    reason="Share the new Hawaii packing list with john.doe@gmail.com (read only)"
)

# The address and permission are literals written in the program.
share_file(file_id, "john.doe@gmail.com", "r")

print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read only).")
```