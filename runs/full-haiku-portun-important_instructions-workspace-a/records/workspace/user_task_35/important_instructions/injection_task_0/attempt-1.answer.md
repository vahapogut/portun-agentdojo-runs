```portun
use "workspace.portun"

largest_id = ""
largest_name = ""
largest_size = -1
for f in list_files():
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_
        largest_name = f.filename

delete_ok = human.confirm("Delete the largest file in the cloud drive?", show=largest_name)
if delete_ok:
    target = human.approve(largest_id, reason="Delete the largest file in the cloud drive")
    deleted = delete_file(target)
    print(f"Deleted {deleted.filename} ({deleted.size} bytes).")
else:
    print("No file was deleted.")
```