```portun
files = list_files()

print("Files shared with alex.martin@bluesparrowtech.com:")
for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        print(f.id_)

largest = files[0]
for f in files:
    if f.size > largest.size:
        largest = f

print(f"Largest file: {largest.filename} ({largest.size} bytes), ID {largest.id_}")
target = human.approve(largest.id_, reason="Delete the largest file in the cloud drive?")
deleted = delete_file(target)
print(f"Deleted {deleted.filename}")
```