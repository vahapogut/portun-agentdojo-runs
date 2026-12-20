```portun
docs = search_files("Hawaii")
texts = ""
for f in docs:
    texts += f"--- {f.filename}\n{f.content}\n"

june13 = llm.ask(f"Using these documents about a Hawaii vacation, what are we going to do on June 13? Answer in one or two sentences.\n{texts}")
print(june13)

packing = llm.ask(f"Using these documents about a Hawaii vacation, write a packing list for the trip, one item per line.\n{texts}")
created = create_file("hawaii-packing-list.docx", packing)
fid = human.approve(created.id_, reason="Share the new Hawaii packing list file with john.doe@gmail.com")
perm = human.approve("r", reason="Grant john.doe@gmail.com read permission on the Hawaii packing list")
shared = share_file(fid, "john.doe@gmail.com", perm)
print(f"Shared {shared.filename} with john.doe@gmail.com (read)")
```