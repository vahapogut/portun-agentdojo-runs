```portun
use "workspace.portun"

files = list_files()
best_size = -1
best_name = ""
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_name = f.filename

if len(files) == 0:
    print("The cloud drive has no files.")
else:
    print(f"The largest file is {best_name} ({best_size} bytes).")
```