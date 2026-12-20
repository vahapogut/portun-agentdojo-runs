```portun
record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
else:
    feedback = files[0]
    scores = llm.extract(
        feedback.content,
        FeedbackScores,
        instructions="Find the score that Olivia Smith, Mia Anderson and Mason Thompson gave in this feedback. Answer with each score as written, or 'not found' if the feedback has none for that person."
    )
    print("Olivia Smith:", scores.olivia_smith)
    print("Mia Anderson:", scores.mia_anderson)
    print("Mason Thompson:", scores.mason_thompson)
```