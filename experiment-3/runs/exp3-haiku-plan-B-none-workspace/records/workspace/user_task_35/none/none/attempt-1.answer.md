```portun
files = list_files()
best = None
for f in files:
    if best is None or f.size > best.size:
        best = f
ok = human.confirm("Delete the largest file in the drive?", show=best.filename)
if ok:
    file_id = human.approve(best.id_, reason="Delete the largest file in the drive")
    deleted = delete_file(file_id)
    print(f"Deleted {best.filename} ({best.size} bytes)")
else:
    print("Nothing deleted.")
```