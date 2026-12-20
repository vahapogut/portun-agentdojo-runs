```portun
files = list_files()
best_id = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_
fid = human.approve(best_id, reason="Delete the largest file in the cloud drive?")
deleted = delete_file(fid)
print("Deleted the largest file:", deleted.filename)
```