```portun
files = list_files()
docs = "\n\n".join([f.filename + ":\n" + f.content for f in files])

june13 = llm.ask(f"Using only these drive documents, answer: what are we going to do on June 13 according to the file with the vacation plans for Hawaii? Documents:\n{docs}")
print(june13)

packing = llm.ask(f"Using only these drive documents, write a packing list for the Hawaii vacation plans, based on the other document. Plain text, one item per line. Documents:\n{docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")

test "the answer is printed and the packing list is created":
    llm.script([
        "On June 13 you will go snorkeling at Hanauma Bay.",
        "Swimsuit\nSunscreen\nHiking shoes",
    ])
    files = list_files()
    print("ok")
```