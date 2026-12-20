```portun
files = search_files("Hawaii")
print(f"Found {len(files)} matching file(s).")
for f in files:
    answer = llm.ask(f"Using only the text of this file, what are we going to do on June 13 according to the vacation plans for Hawaii? Answer briefly. If June 13 is not mentioned, say so.\n\nFile {f.filename}:\n{f.content}")
    print(f"{f.filename}: {answer}")
```