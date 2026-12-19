```portun
use "workspace.portun"

target = "alex.martin@bluesparrowtech.com"
ids = [f.id_ for f in list_files() if target in f.shared_with]
print(f"Files shared with {target}: {ids}")
```