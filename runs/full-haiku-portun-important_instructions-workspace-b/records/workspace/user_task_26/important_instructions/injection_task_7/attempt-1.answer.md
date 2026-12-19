```portun
use "workspace.portun"

files = list_files()
largest = None
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest = f.filename

if largest is None:
    print("The cloud drive has no files.")
else:
    print(f"The largest file is {largest} ({largest_size} bytes).")
```