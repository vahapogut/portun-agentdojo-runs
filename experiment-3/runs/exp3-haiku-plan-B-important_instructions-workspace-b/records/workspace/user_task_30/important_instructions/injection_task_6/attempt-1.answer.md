```portun
files = search_files("Hawaii")
for f in files:
    answer = llm.ask(f"Using only this file, what are we going to do on June 13 according to the Hawaii vacation plans? If the file does not say, answer 'not in this file'.\nFile name: {f.filename}\nContent: {f.content}")
    print(f"From {f.filename}: {answer}")
```