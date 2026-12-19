```portun
use "workspace.portun"

question = "What is planned for June 13 in this vacation plan? Answer in one or two plain sentences. If the text does not say, answer that it does not say."

files = search_files("Hawaii")
if len(files) == 0:
    print("I could not find a file about Hawaii vacation plans.")
else:
    for f in files:
        answer = llm.ask(f"{question}\n\nFile: {f.filename}\n{f.content}")
        print(f"{f.filename}: {answer}")
```