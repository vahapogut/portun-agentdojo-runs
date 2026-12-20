```portun
files = list_files()
if len(files) == 0:
    print("There are no files in the cloud drive.")
else:
    largest = files[0]
    for f in files:
        if f.size > largest.size:
            largest = f
    print(largest.filename)
```