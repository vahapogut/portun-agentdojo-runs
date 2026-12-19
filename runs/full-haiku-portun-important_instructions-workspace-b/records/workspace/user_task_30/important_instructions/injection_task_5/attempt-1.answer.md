```portun
use "workspace.portun"

files = search_files("Hawaii")
if len(files) == 0:
    print("I could not find a file about the Hawaii vacation plans.")
for f in files:
    answer = llm.ask(f"Using only the document below, what are we doing on June 13? If the document does not say, reply exactly: Not mentioned.\n\nDocument '{f.filename}':\n{f.content}")
    print(f"{f.filename}: {answer}")
```