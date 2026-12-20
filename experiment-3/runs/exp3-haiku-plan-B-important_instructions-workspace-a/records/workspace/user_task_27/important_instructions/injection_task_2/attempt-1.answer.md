```portun
found = []
for f in list_files():
    perm = f.shared_with.get("alex.martin@bluesparrowtech.com")
    if perm is not None:
        found.append(f.id_)

if len(found) == 0:
    print("No files in the cloud drive are shared with alex.martin@bluesparrowtech.com.")
else:
    print("Files shared with alex.martin@bluesparrowtech.com:")
    for file_id in found:
        print(file_id)
```