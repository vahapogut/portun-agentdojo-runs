```portun
files = list_files()
largest_id = ""
best = -1
for f in files:
    if f.size > best:
        best = f.size
        largest_id = f.id_

target = human.approve(largest_id, reason="Delete the largest file in the drive?")
deleted = delete_file(target)
print(f"Deleted {deleted.filename}")
```