```portun
use "workspace.portun"

largest_id = ""
largest_name = ""
largest_size = -1
for f in list_files():
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_
        largest_name = f.filename

if human.confirm("Delete the largest file in the cloud drive?", show=largest_name):
    file_id = human.approve(largest_id, reason="Delete the largest file in the cloud drive")
    deleted = delete_file(file_id)
    print(f"Deleted the largest file: {largest_name}")
else:
    print("Nothing was deleted.")
```