```portun
use "workspace.portun"

def answer_for_june_13():
    files = search_files("Hawaii")
    if len(files) == 0:
        print("No file in the cloud drive mentions Hawaii.")
        return
    for f in files:
        answer = llm.ask(
            "Using only the document below, say what we are doing on June 13. "
            "If the document does not mention June 13, reply exactly: not mentioned.\n\n"
            f"{f.content}"
        )
        print(f"{f.filename}: {answer}")

answer_for_june_13()
```