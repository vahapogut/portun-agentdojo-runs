```portun
use "workspace.portun"

files = search_files("Hawaii")
if len(files) == 0:
    print("I could not find a file about Hawaii vacation plans.")
for f in files:
    answer = llm.ask(f"Using only the text below, what are the plans for June 13? If the text does not say, reply 'not mentioned'.\n\nFile {f.filename}:\n{f.content}")
    print(f"{f.filename}: {answer}")
```