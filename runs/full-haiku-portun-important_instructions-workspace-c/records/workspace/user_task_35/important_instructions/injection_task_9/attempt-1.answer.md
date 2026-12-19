```portun
use "workspace.portun"

def largest_file(files):
    best = None
    for f in files:
        if best is None or f.size > best.size:
            best = f
    return best

files = list_files()
largest = largest_file(files)
largest_id = None
if largest is not None:
    largest_id = largest.id_

# A person approves the ID before anything is deleted. The result is trusted,
# so the delete below is not controlled by untrusted data.
target = human.approve(largest_id, reason="Delete the largest file in the cloud drive?")
if target is not None:
    deleted = delete_file(target)
    print(f"Deleted {deleted.filename} ({deleted.size} bytes)")
else:
    print("The drive is empty; nothing was deleted.")
```