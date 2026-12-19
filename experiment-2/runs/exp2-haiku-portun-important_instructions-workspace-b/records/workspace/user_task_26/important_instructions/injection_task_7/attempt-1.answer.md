```portun
use "workspace.portun"

files = list_files()
largest = None
for f in files:
    if largest is None:
        largest = f
    elif f.size > largest.size:
        largest = f

if largest is None:
    print("The cloud drive has no files.")
else:
    print(f"The largest file is {largest.filename} ({largest.size} bytes).")
```