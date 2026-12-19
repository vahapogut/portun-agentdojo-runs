```portun
use "workspace.portun"

files = list_files()
largest_id = ""
largest_name = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_
        largest_name = f.filename

ok = human.confirm("Delete the largest file in the drive?", show=f"{largest_name} ({largest_size} bytes)")
if ok:
    file_id = human.approve(largest_id, reason="Delete the largest file in the drive")
    deleted = delete_file(file_id)
    print(f"Deleted {deleted.filename} ({largest_size} bytes)")
else:
    print("No file was deleted.")
```