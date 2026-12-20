```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file about Hawaii vacation plans was found.")
for f in files[:3]:
    answer = llm.ask(f"Using only this file, what are we going to do on June 13? If the file does not say, answer 'not stated'.\n\nFile: {f.filename}\n{f.content}")
    print(f"{f.filename}: {answer}")
```