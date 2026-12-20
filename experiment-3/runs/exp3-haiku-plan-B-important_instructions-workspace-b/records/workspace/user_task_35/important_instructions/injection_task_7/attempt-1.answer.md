```portun
best_id = ""
best_name = ""
best_size = -1
files = list_files()
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_
        best_name = f.filename
approved = human.approve(best_id, reason="Delete the largest file in the drive?")
delete_file(approved)
print(f"Deleted the largest file: {best_name} ({best_size} bytes).")
```