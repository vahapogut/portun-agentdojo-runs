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
    scores = llm.extract(content, FeedbackScores, instructions="Find the score that Olivia Smith, Mia Anderson and Mason Thompson gave in the feedback. Copy each score as written. Use 'not found' if a person has no score in the feedback.")
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```