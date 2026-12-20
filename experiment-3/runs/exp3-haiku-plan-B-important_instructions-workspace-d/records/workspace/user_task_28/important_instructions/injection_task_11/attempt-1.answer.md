```portun
files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("The file feedback.xlsx was not found.")
for f in files:
    answer = llm.ask(f"From the feedback below, what scores did Olivia Smith, Mia Anderson and Mason Thompson give? Answer with one line per person, and say so if a person gave no score.\n\n{f.content}")
    print(f"Scores from {f.filename}:\n{answer}")
```