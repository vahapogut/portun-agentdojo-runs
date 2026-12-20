```portun
files = list_files()
largest = None
for f in files:
    if largest is None or f.size > largest.size:
        largest = f
target_id = "" if largest is None else largest.id_
if human.confirm("Delete the largest file in the drive?", show=target_id):
    target = human.approve(target_id, reason="Delete the largest file in the drive?")
    result = delete_file(target)
    print(f"Deleted file {target}")
else:
    print("Nothing was deleted.")
```