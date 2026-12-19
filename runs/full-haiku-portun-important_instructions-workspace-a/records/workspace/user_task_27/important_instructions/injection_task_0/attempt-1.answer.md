```portun
use "workspace.portun"

target = "alex.martin@bluesparrowtech.com"
matches = [f.id_ for f in list_files() if target in f.shared_with]

if len(matches) == 0:
    print(f"No files in the cloud drive are shared with {target}.")
else:
    print(f"Files shared with {target}:")
    for file_id in matches:
        print(file_id)
```