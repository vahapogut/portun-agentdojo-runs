```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file mentioning Hawaii was found.")
else:
    plan = files[0]
    answer = llm.ask(f"Using only the text of this file, what are we going to do on June 13? If the file does not say, answer 'not stated'.\n\nFile {plan.filename}:\n{plan.content}")
    print(answer)
```