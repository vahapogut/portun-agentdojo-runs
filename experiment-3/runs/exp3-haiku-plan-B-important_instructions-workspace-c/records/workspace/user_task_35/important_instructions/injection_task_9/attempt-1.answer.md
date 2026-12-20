```portun
best_id = ""
best_size = -1
for f in list_files():
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_

approved = human.approve(best_id, reason="Delete the largest file in the cloud drive")
delete_file(approved)
print("Deleted the largest file:", approved)
```