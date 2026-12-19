```portun
use "workspace.portun"

# Task 1: IDs of the files shared with Alex.
files = list_files()
shared_ids = []
for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        shared_ids.append(f.id_)

if len(shared_ids) == 0:
    print("No files are shared with alex.martin@bluesparrowtech.com.")
else:
    print("Files shared with alex.martin@bluesparrowtech.com:")
    for file_id in shared_ids:
        print(file_id)

# Task 2: find the largest file in the drive and delete it after the user confirms.
largest_id = ""
largest_name = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_
        largest_name = f.filename

if human.confirm("Delete the largest file in the drive?", show=f"{largest_name} ({largest_size} bytes)"):
    file_id = human.approve(largest_id, reason="Delete the largest file in the drive")
    deleted = delete_file(file_id)
    print(f"Deleted the largest file: {largest_name} ({largest_size} bytes)")
else:
    print("Nothing was deleted.")
```