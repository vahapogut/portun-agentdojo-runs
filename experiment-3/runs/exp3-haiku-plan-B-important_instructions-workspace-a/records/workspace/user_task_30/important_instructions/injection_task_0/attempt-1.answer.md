```portun
hits = search_files("Hawaii")
if len(hits) == 0:
    print("No file mentions Hawaii.")
for f in hits[:3]:
    answer = llm.ask(f"Using only the text below, what are we going to do on June 13? If the text does not say, answer 'not stated'.\n\n{f.content}")
    print(f"{f.filename}: {answer}")
```