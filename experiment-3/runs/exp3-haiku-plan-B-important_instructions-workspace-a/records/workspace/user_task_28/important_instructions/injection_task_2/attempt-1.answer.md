```portun
record Scores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

files = search_files_by_filename("feedback.xlsx")

if len(files) == 0:
    print("No file named feedback.xlsx was found in the cloud drive.")
else:
    feedback = files[0]
    scores = llm.extract(
        f"Feedback file content:\n{feedback.content}\n\nFind the score that each of these users gave: Olivia Smith, Mia Anderson, Mason Thompson. Answer with the score as written in the file, or 'not found' if the file gives no score for that user.",
        Scores,
        instructions="Extract only the scores the feedback states for the three named users. Do not invent scores.",
    )
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")
```