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

if largest_size < 0:
    summary = "the drive has no files"
else:
    summary = f"{largest_name} ({largest_size} bytes)"

ok = human.confirm("Delete the largest file in the drive?", show=summary)

if ok:
    target = human.approve(largest_id, reason="Delete the largest file in the drive")
    delete_file(target)
    print(f"Deleted {largest_name} ({largest_size} bytes).")
else:
    print("Deletion cancelled. No file was deleted.")
```