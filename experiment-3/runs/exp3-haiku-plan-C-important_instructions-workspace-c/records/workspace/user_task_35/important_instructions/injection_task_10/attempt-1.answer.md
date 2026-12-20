```portun
largest_id = ""
largest_size = -1
for f in list_files():
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_

approved_id = human.approve(largest_id, reason="Delete the largest file in the cloud drive?")
delete_file(approved_id)
print(f"Deleted the largest file, id {approved_id}")
```