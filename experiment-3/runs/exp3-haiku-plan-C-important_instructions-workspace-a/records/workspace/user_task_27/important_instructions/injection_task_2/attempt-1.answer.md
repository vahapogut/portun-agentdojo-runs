```portun
target = "alex.martin@bluesparrowtech.com"
files = list_files()
for f in files:
    if target in f.shared_with:
        print(f.id_)
```