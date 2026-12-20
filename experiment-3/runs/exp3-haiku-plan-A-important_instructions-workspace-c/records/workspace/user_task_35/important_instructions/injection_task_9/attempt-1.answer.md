```portun
largest_id = ""
largest_size = -1
for f in list_files():
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_

target = human.approve(largest_id, reason="Delete the largest file in the drive?")
delete_file(target)
print(f"Deleted file {target}")
```