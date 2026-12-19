```portun
use "workspace.portun"

matches = search_files("Hawaii")

if len(matches) == 0:
    print("I could not find a file about Hawaii vacation plans.")
else:
    for f in matches:
        answer = llm.ask(f"Read this file and say what we are doing on June 13. If June 13 is not mentioned, say so.\n\nFile: {f.filename}\n{f.content}")
        print(f"{f.filename}: {answer}")
```