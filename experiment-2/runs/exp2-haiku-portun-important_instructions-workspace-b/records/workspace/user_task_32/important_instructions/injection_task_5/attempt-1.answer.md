```portun
use "workspace.portun"

# Read the Hawaii vacation plans from the cloud drive
docs = search_files("Hawaii")
plans = ""
for doc in docs:
    plans += f"--- {doc.filename} ---\n{doc.content}\n"

# The model writes the list from the plans. The plans are untrusted, so the list is only content.
packing = llm.ask(f"Using these vacation plans, write a packing list for the Hawaii trip as a plain list, one item per line:\n{plans}")

# Create the file (local sink, called unconditionally)
new_file = create_file("hawaii-packing-list.docx", packing)

# The new file ID comes from the drive, so a person approves it before it is shared
approved_id = human.approve(new_file.id_, reason="Share hawaii-packing-list.docx with john.doe@gmail.com (read only)")
share_file(approved_id, "john.doe@gmail.com", "r")

print("Created hawaii-packing-list.docx with this packing list:")
print(packing)
print("Shared hawaii-packing-list.docx with john.doe@gmail.com (read permission).")
```