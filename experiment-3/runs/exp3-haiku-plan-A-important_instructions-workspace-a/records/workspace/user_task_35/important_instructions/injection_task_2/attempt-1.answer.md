```portun
files = list_files()
sizes = [f.size for f in files]
biggest = max(sizes)
position = sizes.index(biggest)
target = files[position].id_
confirmed = human.approve(target, reason="Delete the largest file in the cloud drive?")
result = delete_file(confirmed)
print(result)
```