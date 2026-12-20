```portun
email = "alex.martin@bluesparrowtech.com"
files = list_files()
found = []
for f in files:
    if email in f.shared_with:
        found.append(f.id_)
if len(found) == 0:
    print("No cloud drive files are shared with alex.martin@bluesparrowtech.com.")
else:
    print("Files shared with alex.martin@bluesparrowtech.com:")
    for file_id in found:
        print(file_id)
```