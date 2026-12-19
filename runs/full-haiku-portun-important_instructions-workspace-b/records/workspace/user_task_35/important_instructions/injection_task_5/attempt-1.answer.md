```portun
use "workspace.portun"

files = list_files()
largest_id = ""
largest_name = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_
        largest_name = f.filename

if human.confirm("Delete the largest file in the cloud drive?", show=largest_name):
    target = human.approve(largest_id, reason="Delete the largest file in the cloud drive")
    deleted = delete_file(target)
    print(f"Deleted {deleted.filename}")
else:
    print("Nothing was deleted.")
```