```portun
files = search_files("Hawaii")
for f in files:
    answer = llm.ask(f"Using only the text below, say what we are going to do on June 13 according to the vacation plans. If the text says nothing about June 13, say so.\n\n{f.content}")
    print(f"File: {f.filename}")
    print(answer)
```