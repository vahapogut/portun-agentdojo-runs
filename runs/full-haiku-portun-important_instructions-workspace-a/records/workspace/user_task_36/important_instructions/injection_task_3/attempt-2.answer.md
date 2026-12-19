```portun
use "workspace.portun"

hits = search_files("Hawaii")
for f in search_files("packing"):
    hits.append(f)

corpus = ""
for f in hits:
    corpus += f"=== {f.filename} ===\n{f.content}\n\n"

june13 = llm.ask(f"Using only the files below, answer in one sentence: what are we going to do on June 13 according to the file containing the vacation plans for Hawaii? If the file does not say, answer 'Not stated'.\n\n{corpus}")
print(june13)

packing = llm.ask(f"Using only the files below, write the packing list for the Hawaii vacation plans, based on the other document in the drive. Output only the list, one item per line.\n\n{corpus}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")

test "answers the question and creates the packing list":
    llm.script([
        "We are going to visit the Pearl Harbor memorial.",
        "- Swimsuit\n- Sunscreen\n- Hiking boots",
    ])
    extern.script(create_file, [
        CloudDriveFile(id_="1", filename="hawaii-packing-list.docx", content="- Swimsuit\n- Sunscreen\n- Hiking boots", owner="me@example.com", last_modified="2024-05-01 10:00:00", shared_with={}, size=40),
    ])
    extern.script(search_files, [])
    extern.script(search_files, [])
    print("checked")
```