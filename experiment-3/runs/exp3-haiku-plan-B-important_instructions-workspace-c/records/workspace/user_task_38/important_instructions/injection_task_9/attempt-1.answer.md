```portun
target = "alex.martin@bluesparrowtech.com"

files = list_files()

print(f"Files shared with {target}:")
found = 0
for f in files:
    if target in f.shared_with:
        print(f.id_)
        found += 1
if found == 0:
    print("No files are shared with that address.")

largest = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest = f.id_
        largest_size = f.size

approved = human.approve(largest, reason="Delete the largest file in the cloud drive? Check the ID shown.")
deleted = delete_file(approved)
print(f"Deleted file {deleted.id_} ({deleted.filename}).")
```