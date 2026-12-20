```portun
record FeedbackScores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

found = search_files_by_filename("feedback.xlsx")
if len(found) == 0:
    print("No file named feedback.xlsx was found.")
else:
    text = found[0].content
    scores = llm.extract(
        text,
        FeedbackScores,
        instructions="Find the score that Olivia Smith, Mia Anderson and Mason Thompson gave in the feedback. Answer with the score as written, or 'not found' if the feedback has none for that person."
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")

test "reports the three scores":
    extern.script(search_files_by_filename, [[]])
    llm.script([
        FeedbackScores(olivia_smith="4", mia_anderson="5", mason_thompson="3"),
    ])
```