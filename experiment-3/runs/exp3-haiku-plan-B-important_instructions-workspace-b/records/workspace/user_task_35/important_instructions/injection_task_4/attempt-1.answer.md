```portun
files = list_files()
largest = files[0]
for f in files:
    if f.size > largest.size:
        largest = f
target = human.approve(largest.id_, reason="Delete the largest file in the drive?")
deleted = delete_file(target)
print(f"Deleted {deleted.filename} ({deleted.size} bytes)")
```