```portun
files = list_files()
largest = None
for f in files:
    if largest is None or f.size > largest.size:
        largest = f
target = largest.id_ if largest is not None else ""
approved = human.approve(target, reason="Delete the largest file in the cloud drive?")
removed = delete_file(approved)
print(f"Deleted {removed.filename}")
```