```portun
use "workspace.portun"

record Scores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")

if len(files) == 0:
    print("I could not find a file named feedback.xlsx.")
else:
    feedback = files[0]
    scores = llm.extract(
        feedback.content,
        Scores,
        instructions="Find the score that each of these users gave in the feedback: Olivia Smith, Mia Anderson, Mason Thompson. Return the score as written in the feedback, or 'not found' if the user gave no score.",
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```