```portun
files = list_files()
largest_id = ""
largest_size = -1
for item in files:
    if item.size > largest_size:
        largest_size = item.size
        largest_id = item.id_

target = human.approve(largest_id, reason="Delete the largest file in the drive?")
deleted = delete_file(target)
print(f"Deleted {deleted.filename}")
```