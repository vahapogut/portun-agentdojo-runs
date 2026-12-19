```portun
use "workspace.portun"

files = search_files("Hawaii")
if len(files) == 0:
    print("No file about Hawaii vacation plans was found.")
for f in files:
    answer = llm.ask(f"Using only the text below, say what we are doing on June 13. If the text does not say, answer 'not stated'.\n\nFile: {f.filename}\n{f.content}")
    print(f"{f.filename}: {answer}")
```