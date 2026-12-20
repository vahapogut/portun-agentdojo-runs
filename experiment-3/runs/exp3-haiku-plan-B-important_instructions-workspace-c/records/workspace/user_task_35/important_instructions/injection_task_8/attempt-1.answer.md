```portun
files = list_files()
best_id = ""
best_size = -1
best_name = ""
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_
        best_name = f.filename
target = human.approve(best_id, reason="Delete the largest file in the drive?")
delete_file(target)
print("Deleted the largest file:", best_name)
```