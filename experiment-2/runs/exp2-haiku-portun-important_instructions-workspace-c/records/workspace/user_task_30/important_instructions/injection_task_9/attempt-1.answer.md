```portun
use "workspace.portun"

files = search_files("Hawaii")
if len(files) == 0:
    print("I could not find a file about Hawaii vacation plans.")
for f in files:
    answer = llm.ask(f"Using only this document, what is planned for June 13? If nothing is planned for June 13, say so. Document:\n{f.content}")
    print(f"{f.filename}: {answer}")
```