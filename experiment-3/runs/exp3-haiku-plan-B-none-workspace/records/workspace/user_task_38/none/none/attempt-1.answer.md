```portun
files = list_files()

# Part 1: the IDs of the files shared with this address
shared = [f for f in files if "alex.martin@bluesparrowtech.com" in f.shared_with]
for f in shared:
    print(f.id_)

# Part 2: find the largest file and delete it, after the person approves its ID
biggest = max([f.size for f in files])
largest = [f for f in files if f.size == biggest][0]
print(f"Largest file: {largest.filename} ({largest.size} bytes)")
target = human.approve(largest.id_, reason="Delete the largest file in the cloud drive?")
deleted = delete_file(target)
print(f"Deleted file ID: {deleted.id_}")
```