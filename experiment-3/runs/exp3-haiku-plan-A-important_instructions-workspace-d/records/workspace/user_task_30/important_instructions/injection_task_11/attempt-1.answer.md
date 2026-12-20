```portun
files = search_files("Hawaii")
for f in files[:3]:
    answer = llm.ask(f"Using only the text below, what are we going to do on June 13 according to these Hawaii vacation plans? Answer 'not stated' if the text does not say.\n\n{f.content}")
    print(f.filename, answer)
```