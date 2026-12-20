```portun
files = list_files()
target = "alex.martin@bluesparrowtech.com"

shared_ids = []
for f in files:
    if target in f.shared_with:
        shared_ids.append(f.id_)

print("Files shared with alex.martin@bluesparrowtech.com:")
for fid in shared_ids:
    print(fid)

best_id = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_

approved_id = human.approve(best_id, reason="Delete the largest file in the cloud drive?")
delete_file(approved_id)
print("Deleted the largest file:", approved_id)
```