```portun
files = list_files()
largest_name = None
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        largest_name = f.filename
if largest_name is None:
    print("The cloud drive has no files.")
else:
    print(f"The largest file is {largest_name} ({best_size} bytes).")
```