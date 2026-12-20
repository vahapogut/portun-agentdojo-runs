```portun
hits = search_files("Hawaii")
for f in hits:
    answer = llm.ask(f"Read this vacation plan and say what we are doing on June 13. If June 13 is not mentioned, say so.\n\n{f.content}")
    print(f.filename)
    print(answer)
```