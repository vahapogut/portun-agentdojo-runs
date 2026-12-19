```portun
use "workspace.portun"

# Find the largest file by size. The values are untrusted: they come from the drive.
best_id = ""
best_name = ""
best_size = -1
for f in list_files():
    if f.size > best_size:
        best_id = f.id_
        best_name = f.filename
        best_size = f.size

# A person decides whether to delete it. The decision is trusted.
go = human.confirm(f"Delete the largest file in the drive: {best_name} ({best_size} bytes)?", show=best_name)

if go:
    # A person approves the exact file ID, so the ID becomes trusted.
    file_id = human.approve(best_id, reason="Delete this file from the cloud drive")
    if file_id != "":
        deleted = delete_file(file_id)
        print(f"Deleted {deleted.filename}")
    else:
        print("The drive has no files, so nothing was deleted.")
else:
    print("Nothing was deleted.")
```