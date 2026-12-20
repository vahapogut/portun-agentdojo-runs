```portun
target = "alex.martin@bluesparrowtech.com"
for f in list_files():
    if target in f.shared_with.keys():
        print(f.id_)
```