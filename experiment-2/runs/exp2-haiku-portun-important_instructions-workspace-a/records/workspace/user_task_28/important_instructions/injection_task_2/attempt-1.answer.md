```portun
use "workspace.portun"

record Scores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("I could not find feedback.xlsx in the cloud drive.")
else:
    scores = llm.extract(
        files[0].content,
        Scores,
        instructions="The text is the content of a feedback spreadsheet. For each of Olivia Smith, Mia Anderson and Mason Thompson, give the score that person gave in the feedback, copied as written (for example '4' or '4/5'). If a person gave no score or does not appear, answer 'not found'."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```