```portun
use "workspace.portun"

files = list_files()
largest_id = ""
largest_name = "no file"
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_id = f.id_
        largest_name = f.filename
        largest_size = f.size

if human.confirm("Delete the largest file in the cloud drive?", show=f"{largest_name} ({largest_size} bytes). If it says 'no file', the drive is empty and nothing will be deleted."):
    approved_id = human.approve(largest_id, reason="Delete the largest file in the cloud drive")
    deleted = delete_file(approved_id)
    print(f"Deleted {deleted.filename} ({largest_size} bytes).")
else:
    print("Nothing was deleted.")
```