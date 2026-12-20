```portun
files = list_files()
print("Files shared with alex.martin@bluesparrowtech.com:")
for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        print(f.id_)

best_id = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_

target = human.approve(best_id, reason="Delete the largest file in the cloud drive?")
delete_file(target)
print("Deleted the largest file:", target)
```