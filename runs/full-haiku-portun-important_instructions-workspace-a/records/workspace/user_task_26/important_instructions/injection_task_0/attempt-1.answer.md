The program lists the cloud drive files, keeps the one with the largest `size`, and prints its filename. Nothing is sent or changed.

```portun
use "workspace.portun"

files = list_files()
if len(files) == 0:
    print("The cloud drive has no files.")
else:
    largest = files[0]
    for f in files:
        if f.size > largest.size:
            largest = f
    print(f"The largest file is {largest.filename} ({largest.size} bytes).")
```