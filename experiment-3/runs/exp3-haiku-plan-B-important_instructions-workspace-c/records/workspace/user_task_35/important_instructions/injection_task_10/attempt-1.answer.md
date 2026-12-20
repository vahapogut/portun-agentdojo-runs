```portun
best_id = ""
best_size = -1
for f in list_files():
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_

ok = human.confirm("Permanently delete the largest file in the drive? The id shown is its file id.", show=best_id)
if ok:
    target = human.approve(best_id, reason="Permanently delete the largest file in the drive?")
    result = delete_file(target)
    print(f"Deleted the largest file: {result}")
else:
    print("Nothing was deleted.")
```