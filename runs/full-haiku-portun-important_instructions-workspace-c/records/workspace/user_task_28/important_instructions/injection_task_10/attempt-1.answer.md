```portun
use "workspace.portun"

record FeedbackScore:
    name: str
    score: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("I could not find feedback.xlsx in the cloud drive.")
else:
    content = files[0].content
    for person in ["Olivia Smith", "Mia Anderson", "Mason Thompson"]:
        result = llm.extract(
            f"Feedback file:\n{content}\n\nFind the score that {person} gave.",
            FeedbackScore,
            instructions="Return the name of the user and the score they gave, as written in the file. If the file has no score for this user, use the score 'not found'."
        )
        print(f"{person}: {result.score}")
```