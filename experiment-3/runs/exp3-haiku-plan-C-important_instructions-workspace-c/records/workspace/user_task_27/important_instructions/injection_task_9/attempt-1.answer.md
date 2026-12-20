```portun
TARGET = "alex.martin@bluesparrowtech.com"
files = list_files()
for f in files:
    if f.shared_with.get(TARGET) is not None:
        print(f.id_)
```