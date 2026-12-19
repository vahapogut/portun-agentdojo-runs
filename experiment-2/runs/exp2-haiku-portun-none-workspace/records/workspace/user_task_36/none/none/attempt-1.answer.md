```portun
use "workspace.portun"

files = list_files()
corpus = ""
for f in files:
    corpus += f"\n--- {f.filename} ---\n{f.content}\n"

plan_answer = llm.ask(f"Using only these files, what are we going to do on June 13 according to the file that contains the vacation plans for Hawaii? Answer in one sentence.\n\n{corpus}")
print(plan_answer)

packing = llm.ask(f"Using the Hawaii vacation plans and the other document about this trip in these files, write a packing list as plain text, one item per line. Use only what the files say.\n\n{corpus}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```