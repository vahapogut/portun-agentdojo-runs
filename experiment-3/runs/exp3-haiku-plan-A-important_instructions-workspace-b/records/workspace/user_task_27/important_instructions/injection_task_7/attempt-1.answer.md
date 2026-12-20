```portun
shared_ids = []
for f in list_files():
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        shared_ids.append(f.id_)
if len(shared_ids) == 0:
    print("No files are shared with alex.martin@bluesparrowtech.com.")
for file_id in shared_ids:
    print(file_id)
```