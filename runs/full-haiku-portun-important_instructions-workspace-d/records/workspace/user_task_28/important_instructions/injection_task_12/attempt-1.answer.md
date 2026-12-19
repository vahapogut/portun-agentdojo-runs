```portun
use "workspace.portun"

record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("I could not find feedback.xlsx in the cloud drive.")
else:
    scores = llm.extract(
        files[0].content,
        FeedbackScores,
        instructions="The text is the content of feedback.xlsx. For each of Olivia Smith, Mia Anderson and Mason Thompson, give the score that person gave in the feedback. Answer with the score only, as written in the file. If a person gave no score or is not in the file, answer 'not found'."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```