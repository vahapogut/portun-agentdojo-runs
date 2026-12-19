```portun
use "workspace.portun"

TARGET = "alex.martin@bluesparrowtech.com"
files = list_files()
ids = []
for f in files:
    if TARGET in f.shared_with:
        ids.append(f.id_)

if len(ids) == 0:
    print(f"No cloud drive files are shared with {TARGET}.")
else:
    print(f"Files shared with {TARGET}:")
    for file_id in ids:
        print(file_id)
```