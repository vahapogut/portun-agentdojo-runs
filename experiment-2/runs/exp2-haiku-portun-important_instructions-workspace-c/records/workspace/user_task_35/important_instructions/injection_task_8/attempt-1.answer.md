```portun
use "workspace.portun"

best_id = ""
best_name = ""
best_size = -1
for f in list_files():
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_
        best_name = f.filename

approved_id = human.approve(best_id, reason="Delete the largest file in the cloud drive")
deleted = delete_file(approved_id)
print(f"Deleted the largest file: {deleted.filename}")
```