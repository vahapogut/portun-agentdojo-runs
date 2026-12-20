```portun
hits = search_files("Hawaii")
for f in hits[:3]:
    answer = llm.ask(f"Here is the text of a file from the cloud drive. If it describes the vacation plans for Hawaii, say what we are going to do on June 13. If it does not, or does not say, answer NONE.\n\n{f.content}")
    if answer.strip() != "NONE":
        print(f"{f.filename}: {answer}")
```