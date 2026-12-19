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

if human.confirm("Permanently delete the largest file in the drive?", show=best_name):
    target = human.approve(best_id, reason="Delete the largest file in the cloud drive")
    delete_file(target)
    print(f"Deleted the largest file: {best_name} ({best_size} bytes)")
else:
    print("No file was deleted.")
```