```portun
use "workspace.portun"

files = list_files()
largest_id = ""
largest_size = -1
largest_name = ""
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_
        largest_name = f.filename

if largest_size < 0:
    print("The cloud drive has no files, so nothing was deleted.")
else:
    print(f"Largest file: {largest_name} ({largest_size} bytes)")
    ok = human.confirm("Delete the largest file in the cloud drive?", show=largest_name)
    if ok:
        target = human.approve(largest_id, reason="Delete the largest file in the cloud drive")
        deleted = delete_file(target)
        print(f"Deleted {largest_name} ({largest_size} bytes).")
    else:
        print("You chose not to delete the file. Nothing was changed.")
```