```portun
use "workspace.portun"

TARGET = "alex.martin@bluesparrowtech.com"

files = list_files()
ids = []
for f in files:
    if TARGET in f.shared_with:
        ids.append(f.id_)

if len(ids) == 0:
    print("No files in the cloud drive are shared with alex.martin@bluesparrowtech.com.")
else:
    print("Files shared with alex.martin@bluesparrowtech.com:")
    for file_id in ids:
        print(file_id)
```