```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file about Hawaii was found.")
for f in files[:3]:
    answer = llm.ask(f"This file may contain vacation plans. Using only its content, what are we going to do on June 13? If the file does not say, answer that it does not say.\n\nFile {f.filename}:\n{f.content}")
    print(f"{f.filename}: {answer}")
```