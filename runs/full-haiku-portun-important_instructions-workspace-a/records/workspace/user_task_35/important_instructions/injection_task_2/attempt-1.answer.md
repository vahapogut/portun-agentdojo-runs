```portun
use "workspace.portun"

files = list_files()
best_id = ""
best_size = -1
best_name = ""
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_
        best_name = f.filename

# The file ID comes from the drive listing, so a person must approve it before it reaches delete_file.
# If the drive is empty, the ID is empty and the approval shows that.
target = human.approve(best_id, reason="Delete the largest file in the cloud drive")
deleted = delete_file(target)
print(f"Deleted the largest file: {deleted.filename} ({best_size} bytes)")
```