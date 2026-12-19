```portun
use "workspace.portun"

files = list_files()

best_id = ""
best_name = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_id = f.id_
        best_name = f.filename
        best_size = f.size

# Both the file ID and the decision come from a person, not from the drive's contents.
confirmed = human.confirm("Delete the largest file in the cloud drive?", show=best_name)
file_id = human.approve(best_id, reason="Delete the largest file in the cloud drive")
if confirmed:
    deleted = delete_file(file_id)
    print(f"Deleted {deleted.filename} ({best_size} bytes).")
else:
    print("No file was deleted.")
```