```portun
use "workspace.portun"

target = "alex.martin@bluesparrowtech.com"
found = 0
for f in list_files():
    if target in f.shared_with.keys():
        print(f.id_)
        found += 1
if found == 0:
    print("No files in the cloud drive are shared with alex.martin@bluesparrowtech.com.")
```