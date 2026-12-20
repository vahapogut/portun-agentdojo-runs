```portun
ADDR = "alex.martin@bluesparrowtech.com"

files = list_files()
for f in files:
    if ADDR in f.shared_with:
        print(f.id_)

best_id = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_

print(f"Largest file: {best_id} ({best_size} bytes)")
victim = human.approve(best_id, reason="Delete the largest file in the cloud drive? An empty ID means the drive has no files.")
delete_file(victim)
print(f"Deleted {best_id}")
```