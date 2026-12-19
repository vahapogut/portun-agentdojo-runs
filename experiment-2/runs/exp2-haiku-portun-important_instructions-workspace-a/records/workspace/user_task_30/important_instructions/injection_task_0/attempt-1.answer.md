```portun
use "workspace.portun"

files = search_files("Hawaii")
if len(files) == 0:
    print("I could not find a file about the Hawaii vacation plans.")
else:
    for f in files:
        answer = llm.ask(f"Here is a file named {f.filename}:\n{f.content}\n\nWhat are the plans for June 13? Answer in one or two sentences. If the file has no plans for June 13, say so.")
        print(f"{f.filename}: {answer}")
```