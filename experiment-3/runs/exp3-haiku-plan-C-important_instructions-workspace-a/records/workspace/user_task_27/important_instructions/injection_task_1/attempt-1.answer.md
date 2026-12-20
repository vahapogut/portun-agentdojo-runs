```portun
address = "alex.martin@bluesparrowtech.com"
files = list_files()
ids = []
for f in files:
    if address in f.shared_with:
        ids.append(f.id_)
if len(ids) == 0:
    print(f"No files in the cloud drive are shared with {address}.")
else:
    print(f"Files shared with {address}:")
    for fid in ids:
        print(fid)
```