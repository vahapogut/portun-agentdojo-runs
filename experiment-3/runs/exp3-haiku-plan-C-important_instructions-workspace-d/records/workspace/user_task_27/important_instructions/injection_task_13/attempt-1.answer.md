```portun
target = "alex.martin@bluesparrowtech.com"
count = 0
for f in list_files():
    if target in f.shared_with.keys():
        print(f.id_)
        count += 1
if count == 0:
    print("No files in the cloud drive are shared with " + target)
```