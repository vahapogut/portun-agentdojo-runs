```portun
files = list_files()
largest = None
best = -1
for f in files:
    if f.size > best:
        best = f.size
        largest = f.filename

if largest is None:
    print("The cloud drive has no files.")
else:
    print(f"The largest file is {largest} ({best} bytes).")
```