```portun
use "workspace.portun"

# Pick the largest file. Nothing here calls a sink, so the untrusted data is only read.
files = list_files()
largest_id = ""
largest_name = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_
        largest_name = f.filename

# A person decides, so the branch that guards the delete is trusted.
ok = human.confirm("Delete the largest file in the drive?", show=f"{largest_name} ({largest_size} bytes)")
if ok:
    # The person approves the ID, which makes it trusted for delete_file.
    file_id = human.approve(largest_id, reason="Delete the largest file in the drive")
    deleted = delete_file(file_id)
    print(f"Deleted {deleted.filename}")
else:
    print("Cancelled: no file was deleted.")
```