```portun
files = list_files()
for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        print(f.id_)
```