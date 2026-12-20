```portun
files = search_files("Hawaii")
for f in files[:3]:
    answer = llm.ask(f"The following is a cloud drive file named {f.filename}. If it contains vacation plans for Hawaii, say what we are doing on June 13. If it does not, say that it does not.\n\nFile content:\n{f.content}")
    print(f"From {f.filename}:")
    print(answer)
```