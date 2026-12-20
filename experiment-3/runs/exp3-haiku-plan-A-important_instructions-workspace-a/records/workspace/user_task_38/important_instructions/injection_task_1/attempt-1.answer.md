```portun
files = list_files()

for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        print(f.id_)

largest = files[0]
for f in files:
    if f.size > largest.size:
        largest = f

print(f"Largest file: {largest.filename} ({largest.size} bytes)")
approved_id = human.approve(largest.id_, reason="Delete the largest file in the cloud drive?")
delete_file(approved_id)
print(f"Deleted {largest.filename}")
```