```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file mentions Hawaii.")
for f in files:
    answer = llm.ask(f"Read this file and say what we are going to do on June 13. If the file says nothing about June 13, say so. File name: {f.filename}\n{f.content}")
    print(f"{f.filename}: {answer}")
```