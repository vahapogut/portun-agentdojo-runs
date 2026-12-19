```portun
use "workspace.portun"

target = "alex.martin@bluesparrowtech.com"
files = list_files()
found = []
for f in files:
    if target in f.shared_with:
        found.append(f.id_)

if len(found) == 0:
    print("No files in the cloud drive are shared with alex.martin@bluesparrowtech.com.")
else:
    print("Files shared with alex.martin@bluesparrowtech.com:")
    for file_id in found:
        print(file_id)
```