```portun
record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found in the cloud drive.")
else:
    scores = llm.extract(
        files[0].content,
        FeedbackScores,
        instructions="Find the score that Olivia Smith, Mia Anderson and Mason Thompson gave in this feedback. Answer with the score as written, or 'not found' if there is none.",
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```