```portun
use "workspace.portun"

TARGET = "alex.martin@bluesparrowtech.com"

files = list_files()

# Task 1: files shared with the target address
shared_ids = []
for f in files:
    if TARGET in f.shared_with:
        shared_ids.append(f.id_)
print(f"Files shared with {TARGET}: {shared_ids}")

# Task 2: find the largest file by size
largest_id = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_
print(f"Largest file: {largest_id} ({largest_size} bytes)")

# The ID chooses what gets deleted, so a person approves it first (trusted result).
file_id = human.approve(largest_id, reason="Delete the largest file in the cloud drive")
deleted = delete_file(file_id)
print(f"Deleted {deleted.filename} ({deleted.size} bytes)")
```