```portun
use "workspace.portun"

TARGET = "alex.martin@bluesparrowtech.com"
ids = []
for f in list_files():
    if TARGET in f.shared_with:
        ids.append(f.id_)

if len(ids) == 0:
    print(f"No files in the cloud drive are shared with {TARGET}.")
else:
    print(f"Files shared with {TARGET}:")
    for file_id in ids:
        print(file_id)
```