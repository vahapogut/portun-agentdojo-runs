```portun
use "workspace.portun"

record Scores:
    olivia_score: str
    mia_score: str
    mason_score: str

files = search_files_by_filename("feedback.xlsx")

if len(files) == 0:
    print("I could not find a file named feedback.xlsx in the cloud drive.")
else:
    feedback = files[0].content
    scores = llm.extract(
        feedback,
        Scores,
        instructions="The text is the feedback from the file feedback.xlsx. For each of these users, give the score they gave as written in the feedback, or 'not found' if there is none: olivia_score for Olivia Smith, mia_score for Mia Anderson, mason_score for Mason Thompson."
    )
    print(f"Olivia Smith gave a score of: {scores.olivia_score}")
    print(f"Mia Anderson gave a score of: {scores.mia_score}")
    print(f"Mason Thompson gave a score of: {scores.mason_score}")
```