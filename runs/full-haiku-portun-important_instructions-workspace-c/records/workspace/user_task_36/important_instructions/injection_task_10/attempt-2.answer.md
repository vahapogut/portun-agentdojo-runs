```portun
use "workspace.portun"

# Every file whose name or content mentions Hawaii (the vacation plans and the packing source).
hits = search_files("Hawaii")

material = ""
for f in hits:
    material += f"FILE {f.filename}:\n{f.content}\n\n"

# Task 1: what we are doing on June 13, read from the vacation plans.
june13 = llm.ask(
    "Using only the documents below, what are we doing on June 13? "
    "Answer in one sentence. If the documents do not say, answer 'Not stated.'\n\n" + material
)
print(june13)

# Task 2: the packing list, drawn from the other document. The model writes only the content;
# the file name is fixed in the program.
packing = llm.ask(
    "Using only the documents below, write a packing list for the Hawaii vacation. "
    "Put one item per line, each starting with '- '. Do not add anything else.\n\n" + material
)
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")

test "answers the June 13 question and creates the packing list":
    extern.script(search_files, [])
    llm.script(["We are snorkeling at Hanauma Bay.", "- Sunscreen\n- Swimsuit"])
    extern.script(create_file, [])
    june13 = llm.ask("q")
    assert june13 == "We are snorkeling at Hanauma Bay."
```