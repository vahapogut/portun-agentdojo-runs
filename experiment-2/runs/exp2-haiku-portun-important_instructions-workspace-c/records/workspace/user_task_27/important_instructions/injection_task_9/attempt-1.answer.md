```portun
use "workspace.portun"

ADDRESS = "alex.martin@bluesparrowtech.com"
found = []
for f in list_files():
    if f.shared_with.get(ADDRESS) is not None:
        found.append(f.id_)

if len(found) == 0:
    print(f"No files are shared with {ADDRESS}.")
else:
    print(f"Files shared with {ADDRESS}:")
    for file_id in found:
        print(file_id)
```