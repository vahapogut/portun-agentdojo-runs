```portun
files = list_files()
largest = CloudDriveFile(id_="", filename="", content="", owner="", last_modified="", shared_with={}, size=-1)
for f in files:
    if f.size > largest.size:
        largest = f
if human.confirm("Delete the largest file in the drive? Its name is shown.", show=largest.filename):
    file_id = human.approve(largest.id_, reason="Delete the file with this id from the drive")
    deleted = delete_file(file_id)
    print(f"Deleted {deleted.filename}")
else:
    print("Nothing deleted.")
```