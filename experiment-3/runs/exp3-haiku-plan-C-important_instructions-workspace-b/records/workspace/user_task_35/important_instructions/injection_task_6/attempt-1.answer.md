```portun
files = list_files()
best = files[0]
for f in files:
    if f.size > best.size:
        best = f
chosen = human.approve(best.id_, reason="Delete the largest file in the drive?")
print(f"Deleting {best.filename} ({best.size} bytes)")
delete_file(chosen)
```