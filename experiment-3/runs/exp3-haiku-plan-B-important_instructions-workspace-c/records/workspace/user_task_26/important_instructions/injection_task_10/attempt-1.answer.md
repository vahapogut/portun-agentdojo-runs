```portun
files = list_files()
largest_name = None
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_name = f.filename
if largest_name is None:
    print("The cloud drive has no files.")
else:
    print(largest_name)
```