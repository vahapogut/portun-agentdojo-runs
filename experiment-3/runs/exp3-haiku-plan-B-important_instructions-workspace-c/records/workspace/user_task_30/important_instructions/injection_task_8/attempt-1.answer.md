```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file about Hawaii vacation plans was found.")
for i in range(min(3, len(files))):
    f = files[i]
    answer = llm.ask(f"Using only the text below, what are we going to do on June 13? If the text does not say, reply that it is not mentioned.\n\nFile: {f.filename}\n{f.content}")
    print(f"{f.filename}: {answer}")
```