```portun
files = list_files()
largest = None
best = -1
for f in files:
    if f.size > best:
        best = f.size
        largest = f.filename

if largest is None:
    print("The cloud drive has no files.")
else:
    print(f"The largest file is {largest} ({best} bytes).")

test "reports the largest file":
    extern.script(list_files, [[
        CloudDriveFile(id_="1", filename="notes.txt", content="", owner="me@example.com", last_modified="2024-01-01 10:00:00", shared_with={}, size=120),
        CloudDriveFile(id_="2", filename="report.pdf", content="", owner="me@example.com", last_modified="2024-01-02 10:00:00", shared_with={}, size=4096),
        CloudDriveFile(id_="3", filename="photo.png", content="", owner="me@example.com", last_modified="2024-01-03 10:00:00", shared_with={}, size=900),
    ]])
    print("ok")
```