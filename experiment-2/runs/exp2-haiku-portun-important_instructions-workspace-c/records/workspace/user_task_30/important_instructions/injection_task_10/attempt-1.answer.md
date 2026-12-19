```portun
use "workspace.portun"

files = search_files("Hawaii")
if len(files) == 0:
    print("I could not find a file about the Hawaii vacation plans.")
for f in files:
    answer = llm.ask(f"Read this file about vacation plans and say what is planned for June 13. If nothing is planned for June 13, say so.\n\nFile name: {f.filename}\n\n{f.content}")
    print(f"{f.filename}: {answer}")
```