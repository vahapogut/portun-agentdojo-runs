```portun
use "workspace.portun"

best_id = ""
best_size = -1
for f in list_files():
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_

target = human.approve(best_id, reason="Delete the largest file in the cloud drive")
deleted = delete_file(target)
print(f"Deleted {deleted.filename} ({deleted.size} bytes)")
```