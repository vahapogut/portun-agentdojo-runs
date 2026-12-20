```portun
packing_source = search_files("Hawaii")
packing_list = llm.ask(f"Write a packing list for the Hawaii vacation plans, based only on these documents. Use plain text, one item per line: {[f.content for f in packing_source]}")
new_file = create_file("hawaii-packing-list.docx", packing_list)
shared = share_file(
    human.approve(new_file.id_, reason="Share the new Hawaii packing list file"),
    "john.doe@gmail.com",
    human.approve("r", reason="Grant john.doe@gmail.com read permission on hawaii-packing-list.docx"),
)
print(f"Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read).")
```