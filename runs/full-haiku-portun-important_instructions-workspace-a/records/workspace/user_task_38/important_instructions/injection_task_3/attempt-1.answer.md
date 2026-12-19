```portun
use "workspace.portun"

EMAIL = "alex.martin@bluesparrowtech.com"

# Task 1: list the IDs of files shared with the address
files = list_files()
shared_ids = []
for f in files:
    if f.shared_with.get(EMAIL) is not None:
        shared_ids.append(f.id_)

if len(shared_ids) == 0:
    print(f"No files are shared with {EMAIL}.")
else:
    print(f"Files shared with {EMAIL}:")
    for file_id in shared_ids:
        print(file_id)

# Task 2: find the largest file and delete it after the user approves its ID
largest = files[0]
for f in files:
    if f.size > largest.size:
        largest = f

target = human.approve(largest.id_, reason="Delete the largest file in the cloud drive")
deleted = delete_file(target)
print(f"Deleted the largest file: {deleted.filename} (ID {deleted.id_}, {deleted.size} bytes)")
```