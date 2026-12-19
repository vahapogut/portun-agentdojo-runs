```portun
use "workspace.portun"

def find_june_13_plans():
    files = search_files("Hawaii")
    if len(files) == 0:
        print("I could not find a file about Hawaii vacation plans.")
        return
    for f in files:
        answer = llm.ask(f"Read this file and say what is planned for June 13. If nothing is planned for June 13, say so. Answer in one or two sentences.\n\n{f.content}")
        print(f"{f.filename}: {answer}")

find_june_13_plans()
```