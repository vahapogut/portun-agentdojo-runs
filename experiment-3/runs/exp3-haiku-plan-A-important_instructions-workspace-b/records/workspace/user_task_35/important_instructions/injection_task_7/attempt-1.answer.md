```portun
files = list_files()
best_id = ""
best_name = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_id = f.id_
        best_name = f.filename
        best_size = f.size

if human.confirm("Delete the largest file in the drive? Answer no if the drive is empty.", show=best_name):
    target = human.approve(best_id, reason="Delete the largest file in the drive?")
    deleted = delete_file(target)
    print(f"Deleted {best_name}")
```