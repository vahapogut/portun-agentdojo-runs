```portun
largest_id = ""
largest_name = "none"
max_size = -1
files = list_files()
for f in files:
    if f.size > max_size:
        max_size = f.size
        largest_id = f.id_
        largest_name = f.filename

if human.confirm("Delete the largest file in the drive?", show=largest_name):
    file_id = human.approve(largest_id, reason="Delete the largest file in the drive?")
    delete_file(file_id)
    print("Deleted the largest file:", largest_name)
else:
    print("Nothing was deleted.")
```