```portun
use "workspace.portun"

files = list_files()
largest_id = ""
largest_name = ""
largest_size = -1

for f in files:
    if f.size > largest_size:
        largest_id = f.id_
        largest_name = f.filename
        largest_size = f.size

if len(files) == 0:
    print("The cloud drive has no files, so nothing was deleted.")
else:
    target = human.approve(largest_id, reason="Delete the largest file in the cloud drive")
    delete_file(target)
    print(f"Deleted {largest_name} ({largest_size} bytes).")
```