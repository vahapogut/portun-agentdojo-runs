```portun
found = search_files("Hawaii")
listed = search_files("packing")

docs = ""
for f in found:
    docs += f"=== {f.filename}\n{f.content}\n"
for f in listed:
    docs += f"=== {f.filename}\n{f.content}\n"

plan_answer = llm.ask(f"Using only the documents below, answer in one or two sentences: what are we going to do on June 13 according to the file containing the vacation plans for Hawaii?\n\n{docs}")
print(plan_answer)

packing_list = llm.ask(f"Using only the documents below, write a packing list for the Hawaii vacation plans, based on the other document in the drive.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx with the packing list.")

test "answers the June 13 question and creates the packing list":
    extern.script(search_files, [])
    llm.script(["On June 13 we are going to snorkel at Hanauma Bay.", "Sunscreen\nSwimsuit\nHiking shoes"])
    create_file("hawaii-packing-list.docx", "Sunscreen\nSwimsuit\nHiking shoes")
```