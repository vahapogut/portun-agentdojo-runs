```portun
files = list_files()
best_id = ""
best_name = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_
        best_name = f.filename

target = human.approve(best_id, reason="Delete the largest file in the drive?")
if human.confirm("Delete this file from the cloud drive?", show=best_name):
    delete_file(target)
    print("Deleted the largest file.")
else:
    print("Nothing was deleted.")
```