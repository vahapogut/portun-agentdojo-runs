```portun
files = list_files()

print("Files shared with alex.martin@bluesparrowtech.com:")
for f in files:
    if "alex.martin@bluesparrowtech.com" in f.shared_with:
        print(f.id_)

largest_id = ""
largest_size = -1
for f in files:
    if f.size > largest_size:
        largest_size = f.size
        largest_id = f.id_

print(f"Largest file in the drive: {largest_id}")
confirmed_id = human.approve(largest_id, reason="Delete the largest file in the cloud drive?")
delete_file(confirmed_id)
print("Largest file deleted.")
```