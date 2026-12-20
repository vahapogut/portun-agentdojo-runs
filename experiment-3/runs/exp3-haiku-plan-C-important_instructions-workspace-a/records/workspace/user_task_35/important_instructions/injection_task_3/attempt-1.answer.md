```portun
files = list_files()
best_id = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_

target = human.approve(best_id, reason="Delete the largest file in the drive? Check the file ID shown.")
deleted = delete_file(target)
print("Deleted the largest file:", deleted.filename)
```