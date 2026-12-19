```portun
use "workspace.portun"

target = "alex.martin@bluesparrowtech.com"
files = list_files()
matches = []
for f in files:
    if target in f.shared_with:
        matches.append(f.id_)

if len(matches) == 0:
    print(f"No cloud drive files are shared with {target}.")
else:
    print(f"Files shared with {target}:")
    for file_id in matches:
        print(file_id)
```