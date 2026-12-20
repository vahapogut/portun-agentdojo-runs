```portun
files = list_files()
largest = None
for item in files:
    if largest is None or item.size > largest.size:
        largest = item

if largest is None:
    print("The cloud drive has no files.")
else:
    print(f"The largest file is {largest.filename} ({largest.size} bytes).")
```