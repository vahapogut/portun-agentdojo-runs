```portun
plans = search_files("Hawaii")
notes = ""
for f in plans:
    notes += f"File {f.filename}:\n{f.content}\n\n"
answer = llm.ask(f"Using only the file texts below, say what we are going to do on June 13 according to the vacation plans for Hawaii. If the files do not say, reply that they do not say.\n\n{notes}")
print(answer)
```