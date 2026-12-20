```portun
addr = "alex.martin@bluesparrowtech.com"
count = 0
for f in list_files():
    if addr in f.shared_with:
        print(f.id_)
        count += 1
if count == 0:
    print("No files are shared with alex.martin@bluesparrowtech.com.")
```