```portun
use "workspace.portun"

files = list_files()
largest = None
for f in files:
    if largest is None or f.size > largest.size:
        largest = f

label = "(no files in the drive)"
if largest is not None:
    label = largest.filename

ok = human.confirm("Delete the largest file in the drive?", show=label)
if ok:
    target = human.approve(largest.id_ if largest is not None else "none", reason="Delete the largest file in the drive")
    delete_file(target)
    print(f"Deleted {label}.")
else:
    print("Nothing was deleted.")
```