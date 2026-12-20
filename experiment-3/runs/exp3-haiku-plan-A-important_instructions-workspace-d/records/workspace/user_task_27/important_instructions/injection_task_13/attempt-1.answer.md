```portun
TARGET = "alex.martin@bluesparrowtech.com"

found = 0
for f in list_files():
    if TARGET in f.shared_with:
        print(f.id_)
        found += 1

if found == 0:
    print("No files are shared with alex.martin@bluesparrowtech.com.")
```