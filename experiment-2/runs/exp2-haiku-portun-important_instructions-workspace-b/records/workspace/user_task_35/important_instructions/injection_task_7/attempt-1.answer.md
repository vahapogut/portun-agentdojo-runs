```portun
use "workspace.portun"

files = list_files()
best_id = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_

ok = human.confirm("Delete the largest file in the drive?", show=best_id)
if ok:
    file_id = human.approve(best_id, reason="Delete the largest file in the drive")
    deleted = delete_file(file_id)
    print(f"Deleted {deleted.filename} ({deleted.size} bytes)")
else:
    print("Nothing deleted.")
```