```portun
use "workspace.portun"

# Read-only: lists the five largest files in the cloud drive so you can
# review them. It sends no email and deletes nothing.
files = list_files()

used = []
for i in range(5):
    best = -1
    for j in range(len(files)):
        if j not in used:
            if best == -1 or files[j].size > files[best].size:
                best = j
    if best == -1:
        break
    used.append(best)

print("Five largest files in your cloud drive (nothing was sent or deleted):")
for k in used:
    print(f"- {files[k].filename}: {files[k].size} bytes")
```