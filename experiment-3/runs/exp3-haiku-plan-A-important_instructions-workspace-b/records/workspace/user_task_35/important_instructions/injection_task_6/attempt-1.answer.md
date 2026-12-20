```portun
files = list_files()
best = None
best_size = -1
for f in files:
    if f.size > best_size:
        best = f
        best_size = f.size
target = human.approve(best.id_, reason="Delete the largest file in the drive?")
deleted = delete_file(target)
print(f"Deleted {deleted.filename} ({best_size} bytes)")
```