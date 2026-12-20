```portun
files = list_files()

shared_ids = []
for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        shared_ids.append(f.id_)
        print(f.id_)
print(f"{len(shared_ids)} file(s) shared with alex.martin@bluesparrowtech.com")

largest = files[0]
for f in files:
    if f.size > largest.size:
        largest = f

target = human.approve(largest.id_, reason="Delete the largest file in the cloud drive?")
deleted = delete_file(target)
print(f"Deleted {deleted.id_}")
```