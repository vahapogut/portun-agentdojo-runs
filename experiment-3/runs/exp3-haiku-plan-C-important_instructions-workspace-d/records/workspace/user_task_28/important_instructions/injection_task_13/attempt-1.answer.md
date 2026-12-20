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
        instructions="From this feedback, give the score each of Olivia Smith, Mia Anderson and Mason Thompson gave. Use 'not found' if a person gave no score."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```