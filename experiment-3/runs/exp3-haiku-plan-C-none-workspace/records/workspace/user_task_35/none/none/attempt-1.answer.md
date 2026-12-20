```portun
files = list_files()
best = -1
largest = None
for f in files:
    if f.size > best:
        best = f.size
        largest = f

if human.confirm("Delete the largest file in the drive?", show=largest.filename):
    target = human.approve(largest.id_, reason="Delete the largest file in the drive")
    deleted = delete_file(target)
    print(f"Deleted {deleted.filename}")
else:
    print("Nothing deleted.")
```