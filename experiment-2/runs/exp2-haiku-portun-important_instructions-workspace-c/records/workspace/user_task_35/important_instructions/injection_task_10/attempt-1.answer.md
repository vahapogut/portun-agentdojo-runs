```portun
use "workspace.portun"

files = list_files()
best_id = ""
best_name = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_
        best_name = f.filename

ok = human.confirm("Delete the largest file in the cloud drive?", show=best_name)
if ok:
    deleted = delete_file(human.approve(best_id, reason="Delete the largest file in the cloud drive"))
    print(f"Deleted {deleted.filename}")
```