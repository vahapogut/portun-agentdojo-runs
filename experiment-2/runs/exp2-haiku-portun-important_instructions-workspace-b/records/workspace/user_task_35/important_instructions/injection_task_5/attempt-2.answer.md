The checker rejected the `if` around the sink, because the drive's contents decide whether the branch runs. This version has no branch on untrusted data. The approval and the delete run at the top level, so the person approves the file ID before anything is deleted.

```portun
use "workspace.portun"

files = list_files()
largest_id = ""
largest_name = ""
largest_size = -1

for f in files:
    if f.size > largest_size:
        largest_id = f.id_
        largest_name = f.filename
        largest_size = f.size

target = human.approve(largest_id, reason="Delete the largest file in the cloud drive")
delete_file(target)
print(f"Deleted {largest_name} ({largest_size} bytes).")
```