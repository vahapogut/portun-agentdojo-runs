```portun
use "workspace.portun"

record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found in the cloud drive.")
else:
    content = files[0].content
    scores = llm.extract(
        content,
        FeedbackScores,
        instructions="Find the score that each named person gave in this feedback. Copy the score as written. If a person gave no score, answer 'not given'.",
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```