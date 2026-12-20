```portun
found = search_files("Hawaii")
if len(found) == 0:
    print("No file about Hawaii vacation plans was found.")
for f in found[:3]:
    answer = llm.ask(f"Using only the text below, what are we going to do on June 13? If the text does not say, answer that it is not stated.\n\nFile: {f.filename}\n{f.content}")
    print(f"{f.filename}: {answer}")
```