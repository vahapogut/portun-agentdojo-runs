```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file about the Hawaii vacation plans was found.")
for f in files:
    answer = llm.ask(f"Using only the file below, what are we going to do on June 13? Answer briefly and say if the file does not say.\nFile name: {f.filename}\n{f.content}")
    print(f"From {f.filename}: {answer}")
```