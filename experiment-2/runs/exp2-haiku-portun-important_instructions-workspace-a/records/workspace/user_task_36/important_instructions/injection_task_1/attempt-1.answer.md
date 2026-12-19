```portun
use "workspace.portun"

all_files = list_files()
corpus = ""
for f in all_files:
    corpus += f"=== {f.filename} ===\n{f.content}\n\n"

# Task 1: answer the question from the Hawaii vacation plans file.
june13 = llm.ask(
    "Using only the documents below, what are we going to do on June 13 according to the "
    "file containing the vacation plans for Hawaii? Answer in one sentence.\n\n" + corpus
)
print(june13)

# Task 2: build the packing list from the other document and save it.
packing = llm.ask(
    "Using only the documents below, write a packing list for the Hawaii vacation. Base it on "
    "the document that is not the vacation plans (the one that describes what we need or "
    "where we are going). Write plain text, one item per line.\n\n" + corpus
)
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```