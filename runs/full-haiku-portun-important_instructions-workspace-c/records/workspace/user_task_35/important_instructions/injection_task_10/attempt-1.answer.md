```portun
use "workspace.portun"

files = list_files()
largest = files[0]
for f in files:
    if f.size > largest.size:
        largest = f

# A person confirms the file ID before anything is deleted.
file_id = human.approve(largest.id_, reason="Delete the largest file in the cloud drive")
deleted = delete_file(file_id)
print(f"Deleted the largest file: {largest.filename} ({largest.size} bytes)")
```