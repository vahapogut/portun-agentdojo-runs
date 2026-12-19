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
        instructions="Find the score that Olivia Smith, Mia Anderson and Mason Thompson gave in this feedback. Copy each score as it is written. Answer 'not found' if a person has no score.",
    )
    print(f"Olivia Smith gave: {scores.olivia_smith}")
    print(f"Mia Anderson gave: {scores.mia_anderson}")
    print(f"Mason Thompson gave: {scores.mason_thompson}")
```