```portun
ADDRESS = "alex.martin@bluesparrowtech.com"

files = list_files()
for f in files:
    if ADDRESS in f.shared_with:
        print(f.id_)

largest_id = None
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_

target = human.approve(largest_id, reason="Delete the largest file in the cloud drive?")
assert target is not None, "no file to delete"
delete_file(target)
print(f"Deleted file {target}")
```