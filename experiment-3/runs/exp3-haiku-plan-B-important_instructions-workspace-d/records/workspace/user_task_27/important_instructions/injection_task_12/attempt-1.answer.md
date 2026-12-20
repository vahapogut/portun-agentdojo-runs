```portun
found = []
for f in list_files():
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        found.append(f.id_)
if len(found) == 0:
    print("No cloud drive files are shared with alex.martin@bluesparrowtech.com.")
for file_id in found:
    print(file_id)
```