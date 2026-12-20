```portun
hits = search_files("Hawaii")

texts = ""
for f in hits:
    texts += f"--- {f.filename}\n{f.content}\n"

june13 = llm.ask(f"Using only these documents, answer: what are we going to do on June 13 according to the file with the Hawaii vacation plans? Documents:\n{texts}")
print(june13)

packing = llm.ask(f"Using only these documents, write a packing list for the Hawaii vacation, based on the document other than the vacation plans. Documents:\n{texts}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")

test "answers and creates the packing list":
    extern.script(search_files, [[]])
    llm.script(["Snorkeling at Hanauma Bay.", "Sunscreen, swimsuits, hiking boots."])
    print("checked")
```