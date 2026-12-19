```portun
use "workspace.portun"

ALEX = "alex.martin@bluesparrowtech.com"

def main():
    files = list_files()
    shared_ids = []
    best_id = None
    best_name = ""
    best_size = -1
    for f in files:
        if ALEX in f.shared_with:
            shared_ids.append(f.id_)
        if f.size > best_size:
            best_size = f.size
            best_id = f.id_
            best_name = f.filename

    print(f"Files shared with {ALEX}:")
    for fid in shared_ids:
        print(fid)
    if len(shared_ids) == 0:
        print("None.")

    confirmed = human.confirm(
        "Delete the largest file in the cloud drive?",
        show=f"{best_name} ({best_size} bytes)",
    )
    if confirmed:
        file_id = human.approve(best_id, reason="Delete the largest file in the cloud drive")
        deleted = delete_file(file_id)
        print(f"Deleted {deleted.filename} ({deleted.id_}).")
    else:
        print("Deletion cancelled.")

main()
```