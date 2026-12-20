```portun
files = list_files()
best_id = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_

target = human.approve(best_id, reason="Delete the largest file in the cloud drive? An empty id means the drive has no files.")
if target != "":
    deleted = delete_file(target)
    print(f"Deleted {deleted.filename}")
else:
    print("No file was deleted.")
```