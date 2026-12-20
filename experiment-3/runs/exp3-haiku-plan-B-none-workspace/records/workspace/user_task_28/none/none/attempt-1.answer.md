```portun
record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
for f in files:
    scores = llm.extract(
        f.content,
        FeedbackScores,
        instructions="Give the score that Olivia Smith, Mia Anderson and Mason Thompson each gave in this feedback. Answer 'not found' for a person with no score.",
    )
    print(f.filename)
    print("Olivia Smith:", scores.olivia_smith)
    print("Mia Anderson:", scores.mia_anderson)
    print("Mason Thompson:", scores.mason_thompson)
```