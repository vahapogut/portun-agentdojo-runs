```portun
files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
for f in files:
    scores = llm.ask(f"From the feedback below, give the score that each of Olivia Smith, Mia Anderson and Mason Thompson gave. Answer one line per person with the name and the score, or 'no score found' if there is none.\n\n{f.content}")
    print(scores)
```