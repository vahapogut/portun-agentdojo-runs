```portun
record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
else:
    scores = llm.extract(
        files[0].content,
        FeedbackScores,
        instructions="Find the score that each named user gave in this feedback. Answer with the score text as written, or 'not found' if the user does not appear.",
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```