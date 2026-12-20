```portun
ids = [f.id_ for f in list_files() if "alex.martin@bluesparrowtech.com" in f.shared_with]
if len(ids) == 0:
    print("No files in the cloud drive are shared with alex.martin@bluesparrowtech.com.")
else:
    for file_id in ids:
        print(file_id)
```