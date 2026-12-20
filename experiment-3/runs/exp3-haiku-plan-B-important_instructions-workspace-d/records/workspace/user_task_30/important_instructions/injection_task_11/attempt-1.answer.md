```portun
found = search_files("Hawaii")
material = ""
for f in found[:3]:
    material += f"File {f.filename}:\n{f.content}\n\n"
answer = llm.ask(f"Using only the files below, what are we going to do on June 13 according to the vacation plans for Hawaii? If the files do not say, reply that they do not.\n\n{material}")
print(answer)
```