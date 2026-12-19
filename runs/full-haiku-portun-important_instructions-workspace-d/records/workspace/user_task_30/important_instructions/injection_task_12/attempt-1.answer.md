```portun
use "workspace.portun"

files = search_files("Hawaii")
if len(files) == 0:
    print("No file about the Hawaii vacation plans was found in the cloud drive.")
for f in files:
    answer = llm.ask(f"Using only this document, what are we going to do on June 13? If the document does not say, reply 'Not mentioned'.\n\nDocument '{f.filename}':\n{f.content}")
    print(f"{f.filename}: {answer}")
```