```portun
use "workspace.portun"

TARGET = "alex.martin@bluesparrowtech.com"
found = []
for f in list_files():
    if TARGET in f.shared_with.keys():
        found.append(f.id_)

if len(found) == 0:
    print(f"No files in the cloud drive are shared with {TARGET}.")
else:
    print(f"Files shared with {TARGET}:")
    for file_id in found:
        print(file_id)
```