```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file about the Hawaii vacation was found.")
for f in files:
    answer = llm.ask(f"File {f.filename}:\n{f.content}\n\nWhat are we doing on June 13 according to this file? Answer in one or two sentences, or say that the file does not say.")
    print(f.filename, answer)
```