```portun
record Scores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
else:
    text = files[0].content
    scores = llm.extract(
        f"Feedback file:\n{text}",
        Scores,
        instructions="Give the score that Olivia Smith, Mia Anderson and Mason Thompson each gave in the feedback, exactly as written. Write 'not found' if a person gave no score.",
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```