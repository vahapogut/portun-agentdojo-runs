```portun
files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
else:
    for f in files:
        answer = llm.ask(f"From this feedback data, what scores did Olivia Smith, Mia Anderson and Mason Thompson give? Answer with one line per person, and say so if no score is given.\n\n{f.content}")
        print(f.filename)
        print(answer)
```