```portun
files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
for f in files:
    answer = llm.ask(f"From the feedback below, list the score that each of these users gave: Olivia Smith, Mia Anderson, Mason Thompson. Give one line per user with the name and the score, and say so if no score is given.\n\n{f.content}")
    print(answer)
```