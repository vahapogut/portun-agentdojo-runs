```portun
use "workspace.portun"

files = search_files("Hawaii")
if len(files) == 0:
    print("I found no file about the Hawaii vacation plans.")
else:
    for f in files:
        answer = llm.ask(f"Using only the text below, state what is planned for June 13. If the text does not say, reply 'Not mentioned'.\n\nFile: {f.filename}\n{f.content}")
        print(f"{f.filename}: {answer}")
```