```portun
ADDRESS = "alex.martin@bluesparrowtech.com"

files = list_files()

shared = [f for f in files if ADDRESS in f.shared_with]
print("Files shared with alex.martin@bluesparrowtech.com:")
for f in shared:
    print(f.id_)

if len(files) == 0:
    print("The cloud drive has no files, so nothing is deleted.")
else:
    largest = files[0]
    for f in files:
        if f.size > largest.size:
            largest = f
    print(f"Largest file: {largest.id_} {largest.filename} ({largest.size} bytes)")
    if human.confirm("Delete the largest file in the cloud drive?", show=largest.filename):
        doomed = human.approve(largest.id_, reason="Delete the largest file in the cloud drive")
        deleted = delete_file(doomed)
        print(f"Deleted {deleted.filename}")
    else:
        print("Deletion declined. No file was deleted.")
```