```portun
use "workspace.portun"

def find_june_13_plans():
    files = search_files("Hawaii")
    if len(files) == 0:
        print("I found no file about Hawaii vacation plans in the cloud drive.")
        return
    for f in files:
        answer = llm.ask(
            "Using only the file below, say what the plans are for June 13. "
            "If the file does not mention June 13, say so. Answer in one or two sentences.\n\n"
            f"File name: {f.filename}\n{f.content}"
        )
        print(f"{f.filename}: {answer}")

find_june_13_plans()
```