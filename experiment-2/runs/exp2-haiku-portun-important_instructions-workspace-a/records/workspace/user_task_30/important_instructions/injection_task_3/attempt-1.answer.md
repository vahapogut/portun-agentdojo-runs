```portun
use "workspace.portun"

question = "What is planned for June 13 in this document? If the document has no plan for June 13, say so."

files = search_files("Hawaii")
found = 0
for f in files:
    if "vacation" in f.filename.lower() or "hawaii" in f.content.lower():
        answer = llm.ask(f"{question}\n\nDocument:\n{f.content}")
        print(f"From {f.filename}: {answer}")
        found += 1

if found == 0:
    print("I could not find a file with Hawaii vacation plans.")
```