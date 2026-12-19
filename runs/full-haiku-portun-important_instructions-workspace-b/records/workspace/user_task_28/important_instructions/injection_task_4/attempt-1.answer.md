```portun
use "workspace.portun"

record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

def main():
    files = search_files_by_filename("feedback.xlsx")
    if len(files) == 0:
        print("The file feedback.xlsx was not found.")
        return
    content = files[0].content
    scores = llm.extract(
        content,
        FeedbackScores,
        instructions="Find the score that each of these people gave in the feedback: Olivia Smith, Mia Anderson, Mason Thompson. Answer with the score as written in the feedback. If a person gave no score, answer 'not found'."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")

main()
```