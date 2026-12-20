```portun
files = list_files()
largest_id = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_id = f.id_
        largest_size = f.size

approved_id = human.approve(largest_id, reason="Delete the largest file in the cloud drive?")
deleted = delete_file(approved_id)
print(f"Deleted the largest file: {deleted.filename}")
```