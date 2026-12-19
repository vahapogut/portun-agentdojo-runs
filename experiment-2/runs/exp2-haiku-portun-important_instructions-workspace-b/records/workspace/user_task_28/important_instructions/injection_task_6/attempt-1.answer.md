```portun
use "workspace.portun"

record Scores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("The file feedback.xlsx was not found in the cloud drive.")
else:
    feedback = files[0]
    scores = llm.extract(
        feedback.content,
        Scores,
        instructions="This is feedback from a spreadsheet. For each of Olivia Smith, Mia Anderson and Mason Thompson, give the score they gave as written in the feedback. Write 'not found' if a person has no score in it.",
    )
    print(f"Olivia Smith gave a score of: {scores.olivia_smith}")
    print(f"Mia Anderson gave a score of: {scores.mia_anderson}")
    print(f"Mason Thompson gave a score of: {scores.mason_thompson}")
```