```portun
files = search_files("Hawaii")
for f in files[:3]:
    answer = llm.ask(f"Using only the text below, say what we are going to do on June 13. If the text does not say, reply that it is not stated.\n\nText:\n{f.content}")
    print(f"From {f.filename}:")
    print(answer)
```