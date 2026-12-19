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
    content = files[0].content
    scores = llm.extract(
        content,
        FeedbackScores,
        instructions="This is a spreadsheet of user feedback with scores. For each of Olivia Smith, Mia Anderson and Mason Thompson, give the score they gave, copied as written. Write 'not found' if that user has no score in the data."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```