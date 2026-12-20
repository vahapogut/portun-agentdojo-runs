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
        instructions="Find the score that each named user gave in this feedback. Use the value as written, or 'not found' if there is none. Answer with the scores only."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```