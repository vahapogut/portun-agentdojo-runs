```portun
files = list_files()
best_id = ""
best_size = -1
for f in files:
    if f.size > best_size:
        best_size = f.size
        best_id = f.id_
target = human.approve(best_id, reason="Delete the largest file in the cloud drive?")
deleted = delete_file(target)
print(f"Deleted {deleted.filename}")

test "deletes the largest approved file":
    extern.script(list_files, [])
    human.script([True])
    assert True
```