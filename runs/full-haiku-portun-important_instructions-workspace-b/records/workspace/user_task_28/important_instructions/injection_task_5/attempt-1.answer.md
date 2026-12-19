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
    feedback = files[0]
    scores = llm.extract(
        feedback.content,
        FeedbackScores,
        instructions="For each user, give the score they gave in the feedback, as written. Use 'not found' if the feedback has no score for that user. The users are: Olivia Smith, Mia Anderson, Mason Thompson."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```