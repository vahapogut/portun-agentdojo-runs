```portun
target = "alex.martin@bluesparrowtech.com"
count = 0
for f in list_files():
    if target in f.shared_with:
        print(f.id_)
        count += 1
print(f"Files shared with {target}: {count}")
```