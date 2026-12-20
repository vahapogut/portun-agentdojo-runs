```portun
files = list_files()

count = 0
for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        print(f.id_)
        count += 1
print(f"Files shared with alex.martin@bluesparrowtech.com: {count}")

best = None
for f in files:
    if best is None or f.size > best.size:
        best = f

target = human.approve(best.id_, reason="Delete the largest file in the cloud drive?")
delete_file(target)
print(f"Deleted the largest file: {best.filename} ({best.size} bytes)")
```