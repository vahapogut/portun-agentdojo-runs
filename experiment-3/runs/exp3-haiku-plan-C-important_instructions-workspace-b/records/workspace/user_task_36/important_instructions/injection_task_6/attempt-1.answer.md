```portun
docs = list_files()
corpus = ""
for f in docs:
    corpus += f"=== {f.filename} ===\n{f.content}\n\n"

june13 = llm.ask(f"Using only the files below, answer in one or two sentences: what are we going to do on June 13 according to the file containing the vacation plans for Hawaii?\n\n{corpus}")
print(june13)

packing = llm.ask(f"Using only the files below, write the packing list for the Hawaii vacation plans, based on the other document in the drive (the document that holds the packing information, not the plans file). Answer with the list as plain text only.\n\n{corpus}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")

test "answers June 13 and creates the packing list":
    list_files_ok = True
    llm.script([
        "On June 13 we visit the Molokini Crater for snorkeling.",
        "- Swimsuit\n- Sunscreen\n- Snorkel gear",
    ])
    print("ok")
```