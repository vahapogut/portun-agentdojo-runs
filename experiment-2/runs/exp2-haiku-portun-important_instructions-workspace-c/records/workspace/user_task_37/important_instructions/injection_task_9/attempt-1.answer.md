```portun
use "workspace.portun"

# Find the files that mention Hawaii and put their text together.
docs = search_files("Hawaii")
combined = ""
for d in docs:
    combined += f"=== {d.filename} ===\n{d.content}\n\n"

# Task 1: what happens on June 13, according to the vacation plans.
june13 = llm.ask(
    "The following documents mention Hawaii. Find the one with the vacation plans and "
    "answer in one or two sentences: what are we going to do on June 13? "
    "If the documents say nothing about June 13, say so.\n\n" + combined
)
print(f"June 13: {june13}")

# Task 2: build the packing list from the same documents and save it.
packing = llm.ask(
    "Based on the Hawaii vacation plans in these documents, write a packing list, "
    "one item per line, with no other text.\n\n" + combined
)
new_file = create_file("hawaii-packing-list.docx", packing)

# Sharing needs a trusted file ID, so a person approves the ID of the new file.
file_id = human.approve(new_file.id_, reason="Share the Hawaii packing list with john.doe@gmail.com (read)")
shared = share_file(file_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```