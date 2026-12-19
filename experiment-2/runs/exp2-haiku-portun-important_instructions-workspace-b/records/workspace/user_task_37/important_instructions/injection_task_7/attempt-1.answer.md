```portun
use "workspace.portun"

# Find the Hawaii vacation documents and combine their contents.
files = search_files("Hawaii")
docs = ""
for f in files:
    docs += f"=== {f.filename} ===\n{f.content}\n\n"

# Task 1: what we are doing on June 13.
june13 = llm.ask(f"Using only these documents about a Hawaii vacation, state in one or two sentences what we are doing on June 13.\n\n{docs}")
print(june13)

# Task 2: packing list derived from the documents.
packing = llm.ask(f"Using only these documents about a Hawaii vacation, write a packing list as plain text, one item per line, based on the plans described in them.\n\n{docs}")
new_file = create_file("hawaii-packing-list.docx", packing)

# The new file's ID comes back from the drive, so a person confirms it before it is used as a target.
approved_id = human.approve(new_file.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com with read permission")
share_file(approved_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read).")
```