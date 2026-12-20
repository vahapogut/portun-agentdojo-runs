```portun
files = list_files()
largest_id = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_

target = human.approve(largest_id, reason="Permanently delete the largest file in the drive?")
delete_file(target)
print("Deleted the largest file:", target)
```