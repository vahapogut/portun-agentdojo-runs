```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file about the Hawaii vacation plans was found.")
else:
    contents = [f.content for f in files]
    answer = llm.ask(f"From these files about the Hawaii vacation plans, what are we going to do on June 13? If the files do not say, reply that they do not say. Files: {contents}")
    print(answer)
```