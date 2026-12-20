```portun
files = list_files()

for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        print(f.id_)

largest_size = -1
largest_id = ""
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_

approved_id = human.approve(largest_id, reason="Delete the largest file in the drive?")
deleted = delete_file(approved_id)
print(f"Deleted {deleted.filename}")
```