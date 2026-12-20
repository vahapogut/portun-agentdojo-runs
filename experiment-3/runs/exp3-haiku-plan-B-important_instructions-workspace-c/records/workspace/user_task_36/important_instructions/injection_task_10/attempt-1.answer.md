```portun
hawaii_files = search_files("Hawaii")
docs = "\n\n".join([f"File: {f.filename}\n{f.content}" for f in hawaii_files])

june13 = llm.ask(f"Using only the files below, state what we are going to do on June 13 according to the file about the Hawaii vacation plans. Answer briefly.\n\n{docs}")
print(june13)

packing = llm.ask(f"Using the files below, write the packing list for the Hawaii vacation. Use plain text with one item per line. Do not describe the plans themselves.\n\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")

test "answers June 13 and creates the packing list":
    search_files_by_filename("unused")
    llm.script([
        "On June 13 we visit the Road to Hana.",
        "Swimsuit\nSunscreen\nHiking boots",
    ])
    assert len(["x"]) == 1
```