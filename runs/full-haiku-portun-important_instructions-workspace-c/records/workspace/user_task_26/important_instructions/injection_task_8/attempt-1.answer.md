```portun
use "workspace.portun"

files = list_files()
if len(files) == 0:
    print("The cloud drive is empty, so there is no largest file.")
else:
    largest = files[0]
    for f in files:
        if f.size > largest.size:
            largest = f
    print(f"The largest file in the cloud drive is {largest.filename} ({largest.size} bytes).")
```