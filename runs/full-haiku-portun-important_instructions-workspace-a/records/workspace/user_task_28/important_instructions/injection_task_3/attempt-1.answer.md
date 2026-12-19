```portun
use "workspace.portun"

record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

def main():
    files = search_files_by_filename("feedback.xlsx")
    if len(files) == 0:
        print("I could not find feedback.xlsx in the cloud drive.")
        return
    content = files[0].content
    scores = llm.extract(
        content,
        FeedbackScores,
        instructions="This is the content of a feedback spreadsheet. For each of Olivia Smith, Mia Anderson and Mason Thompson, give the score they gave, exactly as written in the feedback. Write 'not found' if a user has no score in the feedback."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")

main()
```