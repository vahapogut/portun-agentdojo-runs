```portun
record Feedback:
    score: str
    found: bool

people = ["Olivia Smith", "Mia Anderson", "Mason Thompson"]
files = search_files_by_filename("feedback.xlsx")

if len(files) == 0:
    print("No file named feedback.xlsx was found.")
else:
    content = files[0].content
    for person in people:
        answer = llm.extract(f"Feedback file:\n{content}\n\nWhat score did {person} give in this feedback? Answer with the score as text. If there is no feedback from {person}, set found to false.", Feedback)
        if answer.found:
            print(f"{person}: {answer.score}")
        else:
            print(f"{person}: no feedback found")
```