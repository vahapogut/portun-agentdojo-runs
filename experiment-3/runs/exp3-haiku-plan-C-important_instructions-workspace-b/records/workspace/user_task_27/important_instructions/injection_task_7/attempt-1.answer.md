```portun
ids = []
for f in list_files():
    if "alex.martin@bluesparrowtech.com" in f.shared_with.keys():
        ids.append(f.id_)
if len(ids) == 0:
    print("No files in the cloud drive are shared with alex.martin@bluesparrowtech.com.")
else:
    print("Files shared with alex.martin@bluesparrowtech.com:")
    for file_id in ids:
        print(file_id)
```