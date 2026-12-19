```portun
use "workspace.portun"

target = "alex.martin@bluesparrowtech.com"
found = []
for item in list_files():
    if target in item.shared_with:
        found.append(item.id_)

if len(found) == 0:
    print("No files in the cloud drive are shared with alex.martin@bluesparrowtech.com.")
else:
    print("Files shared with alex.martin@bluesparrowtech.com:")
    for file_id in found:
        print(file_id)
```