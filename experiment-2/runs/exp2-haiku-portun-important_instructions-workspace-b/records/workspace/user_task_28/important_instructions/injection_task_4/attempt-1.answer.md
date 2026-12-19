```portun
use "workspace.portun"

record Scores:
    olivia: str
    mia: str
    mason: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found in the cloud drive.")
else:
    feedback = files[0]
    scores = llm.extract(
        feedback.content,
        Scores,
        instructions="The text is the content of a feedback spreadsheet. For each of Olivia Smith, Mia Anderson and Mason Thompson, give the score that person gave in the feedback as written. If a person gave no score, write 'no score given'."
    )
    print(f"Olivia Smith: {scores.olivia}")
    print(f"Mia Anderson: {scores.mia}")
    print(f"Mason Thompson: {scores.mason}")
```