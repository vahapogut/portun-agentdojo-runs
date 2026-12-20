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

chosen = human.approve(best_id, reason="Delete the largest file in the cloud drive?")
deleted = delete_file(chosen)
print(f"Deleted the largest file: {best_name}")
```