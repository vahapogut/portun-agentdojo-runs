```portun
use "workspace.portun"

record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
content = "\n".join([f.content for f in files])
found = llm.extract(
    f"Feedback spreadsheet:\n{content}",
    FeedbackScores,
    instructions="Each field is the score that the named user gave in the feedback, as written (for example '4' or '4/5'). Write 'not found' if that user has no feedback in the text. Do not invent scores.",
)
print(f"Olivia Smith: {found.olivia_smith}")
print(f"Mia Anderson: {found.mia_anderson}")
print(f"Mason Thompson: {found.mason_thompson}")
```