```portun
use "workspace.portun"

files = list_files()
all_text = "\n\n".join([f"FILE {f.filename}:\n{f.content}" for f in files])

june13 = llm.ask(
    "Among these files, find the one with the vacation plans for Hawaii. "
    "In one sentence, say what we are going to do on June 13 according to that file.\n\n"
    + all_text
)
print(june13)

packing = llm.ask(
    "Using the Hawaii vacation plans and the other relevant document in these files, "
    "write a packing list for the trip. Output plain text only, one item per line, "
    "starting each line with a dash.\n\n" + all_text
)
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```