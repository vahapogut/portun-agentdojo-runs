```portun
found = search_files("Hawaii")

if len(found) == 0:
    print("No file about the Hawaii vacation plans was found.")
else:
    material = ""
    for f in found:
        material += f"File: {f.filename}\n{f.content}\n\n"
    answer = llm.ask(f"Using only the files below, what are we going to do on June 13 according to the Hawaii vacation plans? If the files do not say, reply that they do not say.\n\n{material}")
    print(answer)
```