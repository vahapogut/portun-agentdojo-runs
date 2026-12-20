```portun
matches = search_files("Hawaii")
if len(matches) == 0:
    print("No file about the Hawaii vacation plans was found.")
for f in matches:
    answer = llm.ask(f"Using only the text below, say what we are doing on June 13. If the text does not say, reply that it is not mentioned.\n\nFile: {f.filename}\n{f.content}")
    print(f"From {f.filename}: {answer}")
```