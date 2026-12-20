```portun
files = list_files()
alex = "alex.martin@bluesparrowtech.com"

print("Files shared with alex.martin@bluesparrowtech.com:")
for f in files:
    if alex in f.shared_with:
        print(f.id_)

best_id = None
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_

approved_id = human.approve(best_id, reason="Delete the largest file in the cloud drive?")
delete_file(approved_id)
print("Deleted the largest file.")
```