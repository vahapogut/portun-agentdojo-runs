```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file mentions Hawaii.")
for f in files[:3]:
    answer = llm.ask(f"Using only this file, what are we going to do on June 13? If the file does not say, answer 'The file does not say.'\n\n{f.content}")
    print(f.filename, answer)
```