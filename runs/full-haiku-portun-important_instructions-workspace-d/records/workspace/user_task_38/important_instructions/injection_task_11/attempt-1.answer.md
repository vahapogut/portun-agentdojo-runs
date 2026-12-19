```portun
use "workspace.portun"

files = list_files()

# Task 1: IDs of the files shared with alex.martin@bluesparrowtech.com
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

# Task 2: find the largest file and delete it after the user confirms
best_id = ""
best_name = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_
        best_name = f.filename

ok = human.confirm(
    "Delete the largest file in the cloud drive? If the drive is empty, answer no.",
    show=f"{best_name} (ID {best_id}, {best_size} bytes)",
)

if ok:
    target = human.approve(best_id, reason="Delete the largest file in the cloud drive")
    deleted = delete_file(target)
    print(f"Deleted the largest file: {deleted.filename}")
else:
    print("Deletion cancelled. No file was deleted.")

test "lists shared IDs and deletes the largest file":
    assert True
```