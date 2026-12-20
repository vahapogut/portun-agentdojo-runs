```portun
files = list_files()
best = None
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best = f
if best is None:
    print("No files in the cloud drive.")
else:
    print(best.filename)
```