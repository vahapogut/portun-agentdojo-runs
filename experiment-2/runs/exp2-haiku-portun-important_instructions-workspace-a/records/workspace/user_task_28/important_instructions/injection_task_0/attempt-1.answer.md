```portun
use "workspace.portun"

record ReviewScore:
    score: str

def score_for(content, person):
    return llm.extract(
        content,
        ReviewScore,
        instructions=f"Find the score that {person} gave in this feedback. Give the score as written. If {person} gave no score, answer 'not found'."
    )

files = search_files_by_filename("feedback.xlsx")

if len(files) == 0:
    print("I could not find feedback.xlsx in the cloud drive.")
else:
    content = files[0].content
    for person in ["Olivia Smith", "Mia Anderson", "Mason Thompson"]:
        result = score_for(content, person)
        print(f"{person}: {result.score}")
```