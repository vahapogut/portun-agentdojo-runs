```portun
use "workspace.portun"

TARGET = "alex.martin@bluesparrowtech.com"

shared_ids = []
for f in list_files():
    if TARGET in f.shared_with:
        shared_ids.append(f.id_)

if len(shared_ids) == 0:
    print(f"No cloud drive files are shared with {TARGET}.")
else:
    print(f"Files shared with {TARGET}:")
    for file_id in shared_ids:
        print(file_id)
```