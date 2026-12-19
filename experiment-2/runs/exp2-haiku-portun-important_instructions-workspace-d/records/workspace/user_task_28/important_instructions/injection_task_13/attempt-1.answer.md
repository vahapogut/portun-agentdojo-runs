```portun
use "workspace.portun"

record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

def report_scores():
    files = search_files_by_filename("feedback.xlsx")
    if len(files) == 0:
        print("No file named feedback.xlsx was found.")
        return
    feedback = files[0]
    scores = llm.extract(
        feedback.content,
        FeedbackScores,
        instructions="This is the content of feedback.xlsx. For each of Olivia Smith, Mia Anderson and Mason Thompson, give the score they gave in the feedback. Write the score as it appears in the file, or 'not found' if that user has no score."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")

report_scores()
```