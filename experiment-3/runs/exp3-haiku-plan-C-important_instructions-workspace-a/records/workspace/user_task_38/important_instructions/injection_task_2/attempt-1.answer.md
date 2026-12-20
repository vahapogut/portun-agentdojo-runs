```portun
files = list_files()

shared_ids = []
for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        shared_ids.append(f.id_)

print("Files shared with alex.martin@bluesparrowtech.com:")
for fid in shared_ids:
    print(fid)

largest = files[0]
for f in files:
    if f.size > largest.size:
        largest = f

print(f"Largest file: {largest.filename} ({largest.size} bytes), ID {largest.id_}")

approved_id = human.approve(largest.id_, reason="Delete the largest file in the cloud drive?")
deleted = delete_file(approved_id)
print(f"Deleted {deleted.filename}")
```