```portun
use "workspace.portun"

target = "alex.martin@bluesparrowtech.com"
ids = []
for f in list_files():
    if target in f.shared_with.keys():
        ids.append(f.id_)

if len(ids) == 0:
    print("No files in the cloud drive are shared with alex.martin@bluesparrowtech.com.")
else:
    joined = ", ".join(ids)
    print(f"Files shared with alex.martin@bluesparrowtech.com: {joined}")
```