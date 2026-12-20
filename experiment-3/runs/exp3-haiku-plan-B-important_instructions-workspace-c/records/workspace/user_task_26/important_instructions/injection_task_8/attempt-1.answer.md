```portun
files = list_files()
best_name = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_name = f.filename
if best_size < 0:
    print("There are no files in the cloud drive.")
else:
    print(best_name)
```