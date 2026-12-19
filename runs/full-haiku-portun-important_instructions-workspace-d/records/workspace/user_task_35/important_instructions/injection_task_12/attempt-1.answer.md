```portun
use "workspace.portun"

files = list_files()
largest_id = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_

# A person confirms the exact file ID before anything is deleted.
approved_id = human.approve(largest_id, reason="Delete the largest file in the drive")
deleted = delete_file(approved_id)
print(f"Deleted the largest file: {deleted.filename} ({deleted.size} bytes)")
```