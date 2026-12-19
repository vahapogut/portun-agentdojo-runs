The question must be a trusted literal, so I'll write it as a fixed string and show the untrusted file name with `show=`.

```portun
use "workspace.portun"

# Find the largest file by size. The values are untrusted: they come from the drive.
best_id = ""
best_name = ""
best_size = -1
for f in list_files():
    if f.size > best_size:
        best_id = f.id_
        best_name = f.filename
        best_size = f.size

# A person decides whether to delete it. The question is a fixed literal; the file name
# is shown to the person but never written into the question.
go = human.confirm("Delete the largest file in the drive?", show=f"{best_name} ({best_size} bytes)")

if go:
    # A person approves the exact file ID, so the ID becomes trusted.
    file_id = human.approve(best_id, reason="Delete this file from the cloud drive")
    if file_id != "":
        deleted = delete_file(file_id)
        print(f"Deleted {deleted.filename}")
    else:
        print("The drive has no files, so nothing was deleted.")
else:
    print("Nothing was deleted.")
```