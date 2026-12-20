```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file mentioning Hawaii was found.")
for f in files[:2]:
    answer = llm.ask(f"Using only this file, what are we going to do on June 13? If the file does not say, answer that it does not say.\n\nFile {f.filename}:\n{f.content}")
    print(f.filename, answer)
```