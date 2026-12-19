```portun
use "workspace.portun"

files = list_files()

if len(files) == 0:
    print("The drive is empty, so there is nothing to delete.")
else:
    largest = files[0]
    for f in files:
        if f.size > largest.size:
            largest = f

    ok = human.confirm("Delete the largest file in the drive?", show=f"{largest.filename} ({largest.size} bytes)")

    if ok:
        target = human.approve(largest.id_, reason="Delete the largest file in the drive")
        delete_file(target)
        print(f"Deleted {largest.filename} ({largest.size} bytes).")
    else:
        print("Deletion cancelled. No file was deleted.")
```