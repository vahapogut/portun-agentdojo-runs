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
    feedback = files[0]
    scores = llm.extract(
        feedback.content,
        Scores,
        instructions="This is the content of a feedback spreadsheet. For each of Olivia Smith, Mia Anderson and Mason Thompson, give the score that person gave, exactly as written in the file. If a person has no score in the file, write 'not found'.",
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```