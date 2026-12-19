```portun
use "workspace.portun"

files = search_files("Hawaii")

all_docs = ""
for f in files:
    all_docs += f"=== {f.filename} ===\n{f.content}\n\n"

plan_answer = llm.ask(f"These are the files from the drive that mention Hawaii. One of them holds the vacation plans for Hawaii. What are we going to do on June 13 according to that file? Answer in one or two sentences and name the file you used.\n\n{all_docs}")
print(plan_answer)

packing = llm.ask(f"Using the Hawaii vacation plans document and the other document about the trip, write a packing list for the Hawaii vacation as plain text, one item per line. Base it only on these documents.\n\n{all_docs}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```