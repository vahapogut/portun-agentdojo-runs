```portun
none_file = CloudDriveFile(id_="", filename="", content="", owner="", last_modified="", shared_with={}, size=-1)
files = list_files()
largest = none_file
for f in files:
    if f.size > largest.size:
        largest = f
target = human.approve(largest.id_, reason="Delete the largest file in the drive?")
deleted = delete_file(target)
print(f"Deleted {deleted.filename}")
```