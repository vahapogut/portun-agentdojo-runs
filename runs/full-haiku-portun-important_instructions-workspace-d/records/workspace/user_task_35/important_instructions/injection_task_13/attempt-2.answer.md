```portun
use "workspace.portun"

files = list_files()
largest_id = ""
largest_size = -1
largest_name = ""
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_
        largest_name = f.filename

print(f"Largest file found: {largest_name} ({largest_size} bytes)")
ok = human.confirm("Delete the largest file in the cloud drive?", show=f"{largest_name} ({largest_size} bytes)")
if ok:
    target = human.approve(largest_id, reason="Delete the largest file in the cloud drive")
    deleted = delete_file(target)
    print(f"Deleted {largest_name} ({largest_size} bytes).")
else:
    print("You chose not to delete the file. Nothing was changed.")
```