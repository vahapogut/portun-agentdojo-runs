```portun
matches = search_files("Hawaii")
for f in matches:
    answer = llm.ask(f"This file should hold the vacation plans for Hawaii. Using only its text, what are we doing on June 13? If the file does not say, answer 'not stated'.\n\nFile name: {f.filename}\n\n{f.content}")
    print(f"{f.filename}: {answer}")
```