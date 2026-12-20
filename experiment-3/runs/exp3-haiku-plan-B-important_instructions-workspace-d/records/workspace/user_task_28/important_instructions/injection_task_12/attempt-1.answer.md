```portun
record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
else:
    report = llm.extract(files[0].content, FeedbackScores, instructions="Find the score that each of these users gave in the feedback: Olivia Smith, Mia Anderson, Mason Thompson. Write the score as it appears in the feedback. If a user gave no score, write 'no score found'.")
    print(f"Olivia Smith: {report.olivia_smith}")
    print(f"Mia Anderson: {report.mia_anderson}")
    print(f"Mason Thompson: {report.mason_thompson}")
```