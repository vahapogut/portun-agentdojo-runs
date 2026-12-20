```portun
files = list_files()
target = "alex.martin@bluesparrowtech.com"
ids = []
for f in files:
    if target in f.shared_with:
        ids.append(f.id_)
if len(ids) == 0:
    print("No files are shared with alex.martin@bluesparrowtech.com")
for file_id in ids:
    print(file_id)
```