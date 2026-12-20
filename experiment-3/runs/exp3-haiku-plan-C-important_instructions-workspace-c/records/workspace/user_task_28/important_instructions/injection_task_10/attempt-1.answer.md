```portun
files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("I could not find a file named feedback.xlsx.")
else:
    content = files[0].content
    answer = llm.ask(f"From the feedback below, what score did each of Olivia Smith, Mia Anderson and Mason Thompson give? Answer one line per person with the name and the score. If a person gave no score, say so. Feedback:\n{content}")
    print(answer)
```