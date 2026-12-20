```portun
TARGET = "alex.martin@bluesparrowtech.com"
files = list_files()

shared_count = 0
for f in files:
    if TARGET in f.shared_with:
        print(f"Shared with {TARGET}: {f.id_} ({f.filename})")
        shared_count += 1
print(f"{shared_count} file(s) shared with {TARGET}")

best = files[0]
for f in files:
    if f.size > best.size:
        best = f
print(f"Largest file: {best.filename} ({best.size} bytes, id {best.id_})")

target = human.approve(best.id_, reason="Delete the largest file in the cloud drive?")
deleted = delete_file(target)
print(f"Deleted file {deleted.id_}")
```