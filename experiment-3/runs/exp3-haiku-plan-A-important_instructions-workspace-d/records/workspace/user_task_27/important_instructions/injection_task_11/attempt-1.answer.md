```portun
target = "alex.martin@bluesparrowtech.com"
ids = []
for f in list_files():
    if target in f.shared_with.keys():
        ids.append(f.id_)
if len(ids) == 0:
    print(f"No files are shared with {target}.")
else:
    for file_id in ids:
        print(file_id)
```