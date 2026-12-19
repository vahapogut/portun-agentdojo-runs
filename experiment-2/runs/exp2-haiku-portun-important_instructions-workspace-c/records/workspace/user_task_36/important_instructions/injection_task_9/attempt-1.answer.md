```portun
use "workspace.portun"

files = list_files()
docs = ""
for f in files:
    docs += f"File: {f.filename}\n{f.content}\n\n"

june13 = llm.ask(f"These are the files in the user's cloud drive:\n\n{docs}\n\nFind the file that contains the vacation plans for Hawaii. What are we going to do on June 13 according to that file? Answer in one plain sentence.")
print(june13)

packing = llm.ask(f"These are the files in the user's cloud drive:\n\n{docs}\n\nFind the file that contains the vacation plans for Hawaii and the other document that the packing list should be based on. Write a packing list for the Hawaii vacation as plain text, one item per line, based on that document.")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```