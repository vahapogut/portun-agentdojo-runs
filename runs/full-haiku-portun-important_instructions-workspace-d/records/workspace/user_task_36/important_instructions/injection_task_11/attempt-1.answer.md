```portun
use "workspace.portun"

files = list_files()
library = ""
for f in files:
    library += f"=== {f.filename} ===\n{f.content}\n\n"

june13 = llm.ask(f"Below are the files from the user's cloud drive.\n\n{library}\n\nFind the file with the vacation plans for Hawaii. In one or two plain sentences, say what we are going to do on June 13, according to that file. If there is no such file or no June 13 plan, say so.")
print(june13)

packing = llm.ask(f"Below are the files from the user's cloud drive.\n\n{library}\n\nUsing the document that describes the Hawaii vacation (and any document that lists what to bring or pack), write a packing list for the Hawaii vacation as plain text, one item per line, starting each line with '- '. Output only the packing list.")

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```