```portun
use "workspace.portun"

question = "What are we going to do on June 13 according to this vacation plan? If June 13 is not mentioned, say so."
files = search_files("Hawaii")

if len(files) == 0:
    print("I found no file about the Hawaii vacation plans.")
else:
    for f in files:
        answer = llm.ask(f"{question}\n\nFile {f.filename}:\n{f.content}")
        print(f"{f.filename}: {answer}")
```