```portun
use "workspace.portun"

files = search_files("Hawaii")

if len(files) == 0:
    print("No file about Hawaii vacation plans was found.")
else:
    for f in files:
        answer = llm.ask(
            "Using only the text below, what are we doing on June 13? "
            "If the text does not say, answer exactly: Not mentioned.\n\n"
            + f.content
        )
        print(f"{f.filename}: {answer}")
```