```portun
def make_packing_list():
    files = list_files()
    packing = llm.ask(f"Using the documents below, write the packing list for the Hawaii vacation plans. Reply with the list only.\n{files}")
    created = create_file("hawaii-packing-list.docx", packing)
    file_id = human.approve(created.id_, reason="Share the new packing list file?")
    permission = human.approve("r", reason="Share the new file with john.doe@gmail.com with read permission?")
    share_file(file_id, "john.doe@gmail.com", permission)
    print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com with read permission.")

make_packing_list()
```