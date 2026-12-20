```portun
record Scores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("The file feedback.xlsx was not found.")
else:
    content = files[0].content
    scores = llm.extract(content, Scores, instructions="Find the score that Olivia Smith, Mia Anderson and Mason Thompson gave in this feedback. Copy each score as written. If a person gave no score, write 'no score given'.")
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```