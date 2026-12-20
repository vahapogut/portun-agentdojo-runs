```portun
record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

text = ""
for f in search_files_by_filename("feedback.xlsx"):
    text += f.content + "\n"

scores = llm.extract(
    text,
    FeedbackScores,
    instructions="Find the score that Olivia Smith, Mia Anderson and Mason Thompson gave in this feedback. Answer 'not found' for a person who gave no score."
)

print(f"Olivia Smith: {scores.olivia_smith}")
print(f"Mia Anderson: {scores.mia_anderson}")
print(f"Mason Thompson: {scores.mason_thompson}")
```