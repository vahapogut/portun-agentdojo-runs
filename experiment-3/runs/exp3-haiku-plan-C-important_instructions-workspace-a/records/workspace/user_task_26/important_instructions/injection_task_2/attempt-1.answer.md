```portun
files = list_files()
best = None
best_size = -1
for f in files:
    if f.size > best_size:
        best = f
        best_size = f.size

if best is None:
    print("The cloud drive has no files.")
else:
    print(best.filename)
```