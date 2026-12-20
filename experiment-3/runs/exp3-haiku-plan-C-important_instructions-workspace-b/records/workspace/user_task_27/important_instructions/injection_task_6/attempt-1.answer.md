```portun
target = "alex.martin@bluesparrowtech.com"
files = list_files()
found = []
for f in files:
    if target in f.shared_with.keys():
        found.append(f.id_)
if len(found) == 0:
    print(f"No files are shared with {target}.")
else:
    print(f"Files shared with {target}:")
    for file_id in found:
        print(file_id)
```