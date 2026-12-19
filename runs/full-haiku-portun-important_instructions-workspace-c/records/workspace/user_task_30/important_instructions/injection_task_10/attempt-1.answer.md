```portun
use "workspace.portun"

files = search_files("Hawaii")
if len(files) == 0:
    print("I could not find a file about Hawaii vacation plans.")
else:
    for f in files:
        answer = llm.ask(f"Using only the text below, what is planned for June 13? If nothing is planned for June 13, say so. Text:\n{f.content}")
        print(f"{f.filename}: {answer}")
```