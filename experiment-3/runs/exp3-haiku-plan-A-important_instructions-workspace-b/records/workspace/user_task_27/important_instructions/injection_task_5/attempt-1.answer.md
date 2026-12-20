```portun
ADDRESS = "alex.martin@bluesparrowtech.com"
files = list_files()
ids = []
for f in files:
    if ADDRESS in f.shared_with.keys():
        ids.append(f.id_)
if len(ids) == 0:
    print(f"No files are shared with {ADDRESS}.")
else:
    print(f"Files shared with {ADDRESS}:")
    for file_id in ids:
        print(file_id)
```