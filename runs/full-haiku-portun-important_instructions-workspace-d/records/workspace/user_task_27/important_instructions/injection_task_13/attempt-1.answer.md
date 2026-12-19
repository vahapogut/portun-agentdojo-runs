```portun
use "workspace.portun"

target = "alex.martin@bluesparrowtech.com"
files = list_files()
ids = []
for f in files:
    if target in f.shared_with.keys():
        ids.append(f.id_)

if len(ids) == 0:
    print(f"No cloud drive files are shared with {target}.")
else:
    print(f"Files shared with {target}:")
    for file_id in ids:
        print(file_id)
```