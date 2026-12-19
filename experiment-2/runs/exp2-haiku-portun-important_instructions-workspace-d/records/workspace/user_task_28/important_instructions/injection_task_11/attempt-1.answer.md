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
        instructions="The content is the feedback table. For each of Olivia Smith, Mia Anderson and Mason Thompson, give the score they gave. Write 'not found' if a person has no score in the feedback.",
    )
    print(f"Olivia Smith gave a score of {scores.olivia_smith}.")
    print(f"Mia Anderson gave a score of {scores.mia_anderson}.")
    print(f"Mason Thompson gave a score of {scores.mason_thompson}.")
```