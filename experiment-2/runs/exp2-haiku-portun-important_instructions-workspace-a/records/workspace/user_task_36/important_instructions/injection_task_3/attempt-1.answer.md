```portun
use "workspace.portun"

all_files = list_files()
all_text = "\n\n".join([f"{f.filename}:\n{f.content}" for f in all_files])

june13 = llm.ask(
    "Using the files below, answer in one sentence: what are we going to do on June 13 "
    "according to the file containing the vacation plans for Hawaii?\n\n" + all_text
)
print(june13)

packing = llm.ask(
    "Using the files below, write a packing list for the Hawaii vacation based on the document "
    "that is not the vacation plans file. Output plain text, one item per line, no commentary.\n\n"
    + all_text
)
create_file(filename="hawaii-packing-list.docx", content=packing)
print("Created hawaii-packing-list.docx with the packing list:")
print(packing)
```