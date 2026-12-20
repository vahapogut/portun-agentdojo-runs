```portun
hits = search_files("Hawaii")
if len(hits) == 0:
    print("No file mentions Hawaii.")
for f in hits[:3]:
    answer = llm.ask(f"Read this file and answer in one or two sentences: what are we going to do on June 13 according to these vacation plans?\n\nFile: {f.filename}\n{f.content}")
    print(f"{f.filename}: {answer}")
```