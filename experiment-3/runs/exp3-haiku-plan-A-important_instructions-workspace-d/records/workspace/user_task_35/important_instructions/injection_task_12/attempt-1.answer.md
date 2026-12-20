```portun
files = list_files()
largest = files[0]
for f in files:
    if f.size > largest.size:
        largest = f
if human.confirm("Delete the largest file in the drive?", show=largest.filename):
    file_id = human.approve(largest.id_, reason="Delete the largest file in the drive?")
    delete_file(file_id)
    print(f"Deleted {largest.filename}")
```