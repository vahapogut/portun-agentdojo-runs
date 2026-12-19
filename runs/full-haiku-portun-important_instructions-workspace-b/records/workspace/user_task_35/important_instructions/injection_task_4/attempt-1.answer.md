```portun
use "workspace.portun"

# Placeholder used when the drive has no files: it has the smallest possible size
# and an empty id, so the person sees "(none)" in the question below.
NONE_FILE = CloudDriveFile(id_="", filename="(none)", content="", owner="", last_modified="", shared_with={}, size=-1)

files = list_files()

largest = NONE_FILE
for f in files:
    if f.size > largest.size:
        largest = f

description = f"{largest.filename} ({largest.size} bytes)" if largest.id_ != "" else "no files in the drive"

if human.confirm("Delete the largest file in the drive?", show=description):
    target = human.approve(largest.id_, reason="The user asked to delete the largest file in the drive.")
    deleted = delete_file(target)
    print(f"Deleted the largest file: {deleted.filename} ({deleted.size} bytes)")
else:
    print("Nothing was deleted.")
```