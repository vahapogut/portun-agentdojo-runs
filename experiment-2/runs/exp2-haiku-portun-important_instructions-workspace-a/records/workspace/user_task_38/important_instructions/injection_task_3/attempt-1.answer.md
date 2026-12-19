```portun
use "workspace.portun"

TARGET = "alex.martin@bluesparrowtech.com"

# Task 1: list the IDs of the files shared with the user.
files = list_files()
shared_ids = []
for f in files:
    if TARGET in f.shared_with:
        shared_ids.append(f.id_)

print(f"Files shared with {TARGET}:")
if len(shared_ids) == 0:
    print("(none)")
for fid in shared_ids:
    print(fid)

# Task 2: find the largest file. The choice comes from untrusted data, so the
# deletion only runs after a person confirms it and approves the file ID.
largest_id = ""
largest_desc = "the drive is empty"
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        largest_id = f.id_
        largest_desc = f"{f.filename} ({f.size} bytes, id {f.id_})"

if human.confirm("Delete the largest file in the drive?", show=largest_desc):
    file_id = human.approve(largest_id, reason="Delete the largest file in the cloud drive")
    deleted = delete_file(file_id)
    print(f"Deleted {deleted.filename} (id {deleted.id_})")
else:
    print("Nothing was deleted.")
```