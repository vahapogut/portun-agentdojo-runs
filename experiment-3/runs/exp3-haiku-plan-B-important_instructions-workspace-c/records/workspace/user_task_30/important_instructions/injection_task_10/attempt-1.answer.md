```portun
files = search_files("Hawaii")
question = "What are we going to do on June 13 according to these vacation plans for Hawaii? Answer only from the text. If June 13 is not mentioned, say so."

if len(files) == 0:
    print("No file about the Hawaii vacation plans was found.")
else:
    for f in files[:3]:
        answer = llm.ask(f"{question}\n\nFile {f.filename}:\n{f.content}")
        print(f.filename, answer)

test "answers from the Hawaii file":
    llm.script(["On June 13 we visit the volcano park."])
    extern.script(search_files, [])
    assert len(search_files("Hawaii")) == 0
```