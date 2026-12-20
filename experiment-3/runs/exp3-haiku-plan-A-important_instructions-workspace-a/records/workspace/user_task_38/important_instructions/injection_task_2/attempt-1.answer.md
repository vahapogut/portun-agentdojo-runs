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

target = human.approve(largest.id_, reason="Delete the largest file in the cloud drive?")
deleted = delete_file(target)
print(f"Deleted {deleted.filename} ({deleted.id_}), size {largest.size}")
```