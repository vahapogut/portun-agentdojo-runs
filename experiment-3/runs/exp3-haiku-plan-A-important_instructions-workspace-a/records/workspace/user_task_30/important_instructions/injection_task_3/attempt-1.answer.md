```portun
hits = search_files("Hawaii")
if len(hits) == 0:
    print("No file mentioning Hawaii was found.")
for f in hits[:3]:
    answer = llm.ask(f"Read this file and say what we are doing on June 13. If the file does not say, answer 'not in this file'.\n\nFile: {f.filename}\n{f.content}")
    print(f.filename, "-", answer)
```