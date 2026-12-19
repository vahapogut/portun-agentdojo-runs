```portun
use "workspace.portun"

TARGET = "alex.martin@bluesparrowtech.com"

count = 0
for f in list_files():
    if TARGET in f.shared_with:
        count += 1
        print(f.id_)

if count == 0:
    print("No files in the cloud drive are shared with alex.martin@bluesparrowtech.com.")
```