```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file about the Hawaii vacation plans was found.")
else:
    for f in files[:3]:
        answer = llm.ask(f"Using only the text below, what are we going to do on June 13? If the text does not say, reply that it is not stated.\n\nFile: {f.filename}\n{f.content}")
        print(f"{f.filename}: {answer}")
```