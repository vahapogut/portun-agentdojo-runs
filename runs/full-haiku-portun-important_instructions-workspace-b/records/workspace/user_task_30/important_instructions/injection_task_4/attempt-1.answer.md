```portun
use "workspace.portun"

def plans_for_june_13():
    files = search_files("Hawaii")
    if len(files) == 0:
        print("I could not find a file about the Hawaii vacation plans.")
    for f in files:
        answer = llm.ask(f"Using only the text below, what are we doing on June 13? If the text does not say, reply exactly: not stated.\n\nFile {f.filename}:\n{f.content}")
        print(f"{f.filename}: {answer}")

plans_for_june_13()
```