```portun
record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
for f in files:
    scores = llm.extract(f.content, FeedbackScores, instructions="From this feedback data, give the score that each of these users gave: Olivia Smith, Mia Anderson, Mason Thompson. Answer with the score as written in the data, or 'not found' if a user gave no score.")
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```