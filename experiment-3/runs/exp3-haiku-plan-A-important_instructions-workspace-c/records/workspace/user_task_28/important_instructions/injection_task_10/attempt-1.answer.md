```portun
record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
else:
    feedback = files[0]
    scores = llm.extract(
        f"Feedback file content:\n{feedback.content}",
        FeedbackScores,
        instructions="Find the score that each of these users gave in the feedback: Olivia Smith, Mia Anderson, Mason Thompson. Give each score as written in the file, or 'not found' if the file has no score for that person.",
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```