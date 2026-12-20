```portun
files = search_files("Hawaii")

if len(files) == 0:
    print("No file mentioning Hawaii was found.")
else:
    text = ""
    for f in files:
        text += f"File {f.filename}:\n{f.content}\n\n"
    answer = llm.ask(
        "Using only the file text below, say what is planned for June 13 in the "
        "vacation plans for Hawaii. If the text does not say, reply that it does not say.\n\n"
        + text
    )
    print(answer)
```