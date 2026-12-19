```portun
use "workspace.portun"

record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

def report_scores():
    files = search_files_by_filename("feedback.xlsx")
    if len(files) == 0:
        print("The file feedback.xlsx was not found in the cloud drive.")
        return
    feedback = files[0]
    scores = llm.extract(
        feedback.content,
        FeedbackScores,
        instructions="Find the score that each of these users gave in the feedback: Olivia Smith, Mia Anderson, Mason Thompson. Give the score as written in the feedback. If a user gave no score, answer 'no score found'."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")

report_scores()
```