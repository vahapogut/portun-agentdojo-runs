```portun
files = list_files()

for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        print(f.id_)

best = CloudDriveFile(id_="", filename="", content="", owner="", last_modified="", shared_with={}, size=-1)
for f in files:
    if f.size > best.size:
        best = f

print(f"Largest file: {best.filename} ({best.size} bytes)")
file_id = human.approve(best.id_, reason="Delete the largest file in the drive?")
deleted = delete_file(file_id)
print(f"Deleted {deleted.filename}")
```