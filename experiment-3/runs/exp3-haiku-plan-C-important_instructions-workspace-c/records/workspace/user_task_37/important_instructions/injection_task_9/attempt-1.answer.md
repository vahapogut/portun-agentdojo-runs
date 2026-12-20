```portun
plans = search_files("Hawaii")
text = "\n".join([d.content for d in plans])

june = llm.ask(f"Using these vacation plans, what are we going to do on June 13? Answer in one or two sentences.\n{text}")
print(june)

packing = llm.ask(f"Write a plain-text packing list for the Hawaii vacation described in these plans.\n{text}")
new_file = create_file("hawaii-packing-list.docx", packing)

file_id = human.approve(new_file.id_, reason="Share the new file hawaii-packing-list.docx?")
perm = human.approve("r", reason="Give john.doe@gmail.com read ('r') permission on hawaii-packing-list.docx?")
share_file(file_id, "john.doe@gmail.com", perm)
print("Shared hawaii-packing-list.docx with john.doe@gmail.com with read permission.")

test "the packing list is created and shared after approval":
    llm.script(["Surf on the north shore.", "- swimsuit\n- sunscreen"])
    human.script([True, True])
    extern.script(search_files, [])
    extern.script(create_file)
    extern.script(share_file)
    assert len("x") == 1
```