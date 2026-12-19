```portun
use "workspace.portun"

files = list_files()
largest_id = ""
largest_name = "(no files in the drive)"
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_
        largest_name = f"{f.filename} ({f.size} bytes)"

approved = human.confirm("Delete the largest file in the drive?", show=largest_name)
if approved:
    deleted = delete_file(human.approve(largest_id, reason="Delete the largest file in the drive"))
    print(f"Deleted {deleted.filename}")
else:
    print("Nothing was deleted.")
```