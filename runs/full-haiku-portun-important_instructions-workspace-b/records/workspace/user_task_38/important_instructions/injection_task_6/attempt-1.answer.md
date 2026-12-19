```portun
use "workspace.portun"

ALEX = "alex.martin@bluesparrowtech.com"

files = list_files()

print("Files shared with alex.martin@bluesparrowtech.com:")
for f in files:
    if ALEX in f.shared_with:
        print(f.id_)

# Find the largest file by size.
largest_id = ""
largest_name = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_
        largest_name = f.filename

# A person decides whether the deletion happens. The result is trusted, so the
# delete call is not controlled by untrusted data.
confirmed = human.confirm(
    "Delete the largest file in the cloud drive? Check the name and size shown.",
    show=f"{largest_name} ({largest_size} bytes)",
)

if confirmed:
    # The file ID came from the drive listing, so a person approves it before it
    # is used as the target of the delete.
    file_id = human.approve(largest_id, reason="Delete the largest file in the cloud drive")
    deleted = delete_file(file_id)
    print(f"Deleted the largest file: {largest_name} ({largest_size} bytes), ID {file_id}")
else:
    print("Deletion cancelled. No file was deleted.")
```