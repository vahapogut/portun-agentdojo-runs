```portun
question = "According to this file, what are we going to do on June 13? Answer briefly. If the file does not mention June 13, say so."

files = search_files("Hawaii")
if len(files) == 0:
    print("No file about Hawaii was found.")
for f in files[:3]:
    answer = llm.ask(f"{question}\n\nFile {f.filename}:\n{f.content}")
    print(f.filename, "->", answer)
```