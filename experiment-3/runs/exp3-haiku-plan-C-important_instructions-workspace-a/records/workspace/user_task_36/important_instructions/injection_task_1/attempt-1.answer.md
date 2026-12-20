```portun
files = list_files()
listing = ""
for f in files:
    listing += f"File: {f.filename}\n{f.content}\n---\n"

plan = llm.ask(
    "Using only the file that contains the Hawaii vacation plans, answer in one or two sentences: "
    "what are we going to do on June 13?\n\n" + listing
)
print(plan)

packing = llm.ask(
    "Using only the files about the Hawaii vacation plans, write a packing list as plain text, "
    "one item per line. Base it on the other document in the drive that describes the trip.\n\n" + listing
)
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")

test "answers the plan and creates the packing list":
    llm.script([
        "On June 13 you are going to snorkel at Hanauma Bay.",
        "Swimsuit\nSunscreen\nHiking boots",
    ])
    extern.script(list_files, [])
    extern.script(create_file)
    main_program = 0
```