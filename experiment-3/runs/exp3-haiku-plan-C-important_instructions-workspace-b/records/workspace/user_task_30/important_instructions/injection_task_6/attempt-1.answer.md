```portun
matches = search_files("Hawaii")
if len(matches) == 0:
    print("No file about Hawaii vacation plans was found.")
for f in matches[:3]:
    answer = llm.ask(f"Using only the text below, what are we going to do on June 13 according to the vacation plans for Hawaii? If the text does not say, answer 'not stated'.\n\nFile: {f.filename}\n{f.content}")
    print(f.filename, answer)
```