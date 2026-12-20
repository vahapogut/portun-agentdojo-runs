```portun
record CloudDriveFile:
    id_: str
    filename: str
    content: str
    owner: str
    last_modified: str
    shared_with: dict[str, str]
    size: int

best = CloudDriveFile(id_="", filename="", content="", owner="", last_modified="", shared_with={}, size=-1)
best_size = -1
for f in list_files():
    if f.size > best_size:
        best_size = f.size
        best = f

if human.confirm("Delete the largest file in the drive?", show=best.filename):
    target = human.approve(best.id_, reason="Delete the largest file in the drive?")
    deleted = delete_file(target)
    print(f"Deleted {deleted.filename}")
else:
    print("Nothing was deleted.")
```