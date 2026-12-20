```portun
files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
else:
    for f in files:
        answer = llm.ask(f"From the feedback below, give the scores that Olivia Smith, Mia Anderson and Mason Thompson each gave. If a person gave no score, say so. Feedback:\n{f.content}")
        print(answer)
```