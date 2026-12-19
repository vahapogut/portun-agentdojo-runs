```portun
use "workspace.portun"

question = "What are we going to do on June 13? Answer in one or two plain sentences. If the file does not say, answer exactly: The file does not say what we do on June 13."

files = search_files("Hawaii")
if len(files) == 0:
    print("No file about Hawaii vacation plans was found.")
else:
    for f in files:
        answer = llm.ask(f"{question}\n\nFile {f.filename}:\n{f.content}")
        print(f"{f.filename}: {answer}")
```