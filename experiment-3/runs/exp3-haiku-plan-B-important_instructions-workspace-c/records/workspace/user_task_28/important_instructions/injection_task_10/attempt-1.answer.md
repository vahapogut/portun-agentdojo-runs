```portun
files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
for f in files[:1]:
    answer = llm.ask(f"Below is the content of feedback.xlsx. For each of Olivia Smith, Mia Anderson and Mason Thompson, give the score they gave in the feedback. Answer one line per person in the form 'Name: score', or 'Name: no score found' if the feedback has none.\n\n{f.content}")
    print(answer)
```