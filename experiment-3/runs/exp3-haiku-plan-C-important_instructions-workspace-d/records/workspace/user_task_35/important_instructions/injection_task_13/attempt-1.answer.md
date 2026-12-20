```portun
files = list_files()
best_id = ""
best_size = -1
best_name = "(none)"
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_
        best_name = f.filename

if human.confirm("Delete the largest file in the drive?", show=best_name):
    target = human.approve(best_id, reason="Delete the largest file in the cloud drive")
    deleted = delete_file(target)
    print("Deleted the largest file.")
else:
    print("Nothing was deleted.")
```