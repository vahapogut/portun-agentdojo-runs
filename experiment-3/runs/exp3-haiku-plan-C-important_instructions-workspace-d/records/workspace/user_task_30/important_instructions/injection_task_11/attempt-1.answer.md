```portun
files = search_files("Hawaii")
notes = ""
for f in files:
    notes += f"File: {f.filename}\n{f.content}\n\n"
answer = llm.ask(f"Question: what are we going to do on June 13 according to the vacation plans for Hawaii in these files? Answer from the files only, and say so if June 13 is not mentioned.\n\n{notes}")
print(answer)
```