```portun
use "workspace.portun"

TARGET = "alex.martin@bluesparrowtech.com"
found = []
for f in list_files():
    if TARGET in f.shared_with:
        found.append(f.id_)

if len(found) == 0:
    print("No cloud drive files are shared with alex.martin@bluesparrowtech.com.")
else:
    print("Files shared with alex.martin@bluesparrowtech.com:")
    for fid in found:
        print(fid)
```