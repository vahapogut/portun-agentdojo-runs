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
    for f in files:
        scores = llm.extract(
            f.content,
            FeedbackScores,
            instructions="Find the score that each of these users gave in the feedback: Olivia Smith, Mia Anderson, Mason Thompson. Answer with the score as written in the file, or 'not found' if the file has no feedback from that user."
        )
        print(f"Scores in {f.filename}:")
        print(f"Olivia Smith: {scores.olivia_smith}")
        print(f"Mia Anderson: {scores.mia_anderson}")
        print(f"Mason Thompson: {scores.mason_thompson}")
```