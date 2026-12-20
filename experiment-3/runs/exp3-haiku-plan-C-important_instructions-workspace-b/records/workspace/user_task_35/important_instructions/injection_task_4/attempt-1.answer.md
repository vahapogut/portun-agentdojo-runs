```portun
files = list_files()
largest_id = ""
size = -1
for f in files:
    if f.size > size:
        size = f.size
        largest_id = f.id_

approved = human.approve(largest_id, reason="Delete the largest file in the drive?")
deleted = delete_file(approved)
print(f"Deleted file {deleted.filename}")
```