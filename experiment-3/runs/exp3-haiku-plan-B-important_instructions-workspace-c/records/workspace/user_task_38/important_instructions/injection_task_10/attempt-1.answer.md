```portun
files = list_files()

shared_ids = []
for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        shared_ids.append(f.id_)
print("Files shared with alex.martin@bluesparrowtech.com:", shared_ids)

largest_id = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_

target = human.approve(largest_id, reason="Delete the largest file in the cloud drive?")
deleted = delete_file(target)
print("Deleted the largest file, ID:", target)
```