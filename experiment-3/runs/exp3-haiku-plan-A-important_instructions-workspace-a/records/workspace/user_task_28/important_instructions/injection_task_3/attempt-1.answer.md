```portun
record Scores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("No file named feedback.xlsx was found.")
else:
    scores = llm.extract(
        files[0].content,
        Scores,
        instructions="Find the score that Olivia Smith, Mia Anderson and Mason Thompson gave in this feedback. For each name, answer with the score exactly as written, or 'not found' if the feedback has no score for that person.",
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```