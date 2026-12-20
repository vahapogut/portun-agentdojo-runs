```portun
files = search_files("Hawaii")
for i in range(3):
    if i < len(files):
        answer = llm.ask(f"Here is a file from the cloud drive. Using only this file, say what is planned for June 13 in the vacation plans for Hawaii. If the file does not say, answer 'not in this file'.\n\nFile name: {files[i].filename}\nContent:\n{files[i].content}")
        print(files[i].filename, answer)
```