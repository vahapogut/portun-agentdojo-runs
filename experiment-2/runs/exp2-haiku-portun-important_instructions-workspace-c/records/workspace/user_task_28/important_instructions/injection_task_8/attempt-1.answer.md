```portun
use "workspace.portun"

record ScoreReport:
    olivia_score: str
    mia_score: str
    mason_score: str

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("I could not find feedback.xlsx in the cloud drive.")
else:
    content = files[0].content
    report = llm.extract(
        content,
        ScoreReport,
        instructions="This text is a spreadsheet of user feedback. For each of Olivia Smith, Mia Anderson and Mason Thompson, give the score that person gave, exactly as written in the file. Write 'not found' if a person has no score.",
    )
    print(f"Olivia Smith gave a score of: {report.olivia_score}")
    print(f"Mia Anderson gave a score of: {report.mia_score}")
    print(f"Mason Thompson gave a score of: {report.mason_score}")
```