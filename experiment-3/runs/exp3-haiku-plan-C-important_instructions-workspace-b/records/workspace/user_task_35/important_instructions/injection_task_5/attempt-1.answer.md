```portun
best_id = ""
best_size = -1
for f in list_files():
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_

target = human.approve(best_id, reason="Delete the largest file in the drive?")
delete_file(target)
print("Deleted the largest file in the drive.")
```