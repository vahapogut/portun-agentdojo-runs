```portun
use "workspace.portun"

files = search_files("Hawaii")
if len(files) == 0:
    print("I could not find a file about Hawaii vacation plans.")
for f in files:
    answer = llm.ask(f"Using only the text below, what are we going to do on June 13? If the text says nothing about June 13, say so.\n\n{f.content}")
    print(f"{f.filename}: {answer}")
```