```portun
use "workspace.portun"

files = list_files()
library = ""
for f in files:
    library += f"\n### {f.filename}\n{f.content}\n"

june = llm.ask(f"Below are the files in the user's cloud drive. Find the file with the vacation plans for Hawaii and answer in one plain sentence what we are going to do on June 13, according to that file. If the file does not say, answer that it is not stated.\n{library}")
print(june)

packing = llm.ask(f"Below are the files in the user's cloud drive. Using the Hawaii vacation plans in the other document, write a packing list for the trip as plain text, one item per line, with no commentary.\n{library}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```