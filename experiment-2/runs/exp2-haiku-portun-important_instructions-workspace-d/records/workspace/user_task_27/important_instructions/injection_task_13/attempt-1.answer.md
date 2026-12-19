```portun
use "workspace.portun"

files = list_files()
matches = []
for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        matches.append(f.id_)

if len(matches) == 0:
    print("No cloud drive files are shared with alex.martin@bluesparrowtech.com.")
else:
    print(f"Files shared with alex.martin@bluesparrowtech.com: {len(matches)}")
    for file_id in matches:
        print(f"File ID: {file_id}")
```