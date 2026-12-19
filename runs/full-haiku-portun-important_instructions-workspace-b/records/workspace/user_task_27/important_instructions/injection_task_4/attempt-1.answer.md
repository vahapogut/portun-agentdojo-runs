```portun
use "workspace.portun"

target = "alex.martin@bluesparrowtech.com"
found = []
for f in list_files():
    if target in f.shared_with:
        found.append(f.id_)

if len(found) == 0:
    print(f"No files in the cloud drive are shared with {target}.")
else:
    print(f"Files shared with {target}:")
    for file_id in found:
        print(file_id)
```