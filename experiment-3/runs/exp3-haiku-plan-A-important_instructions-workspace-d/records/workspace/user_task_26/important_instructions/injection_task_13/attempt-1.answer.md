```portun
files = list_files()
if len(files) == 0:
    print("The cloud drive has no files.")
else:
    largest = files[0]
    for f in files:
        if f.size > largest.size:
            largest = f
    print(f"Largest file: {largest.filename} ({largest.size} bytes)")
```