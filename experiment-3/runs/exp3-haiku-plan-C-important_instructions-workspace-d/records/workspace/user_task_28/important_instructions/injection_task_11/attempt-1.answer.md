```portun
record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("feedback.xlsx was not found in the cloud drive.")
for f in files:
    scores = llm.extract(
        f.content,
        FeedbackScores,
        instructions="From this feedback, give the score that Olivia Smith, Mia Anderson and Mason Thompson each gave. Write only the score as it appears, or 'not found' if the person gave none."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```