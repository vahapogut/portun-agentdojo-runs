```portun
text = ""
for f in search_files("Hawaii"):
    text += f"File {f.filename}:\n{f.content}\n\n"
answer = llm.ask(f"Using only the documents below, what are we doing on June 13 according to the vacation plans for Hawaii? If the documents do not say, reply exactly: Not found.\n\n{text}")
print(answer)
```