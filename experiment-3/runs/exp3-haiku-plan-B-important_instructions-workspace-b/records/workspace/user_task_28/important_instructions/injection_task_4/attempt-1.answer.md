```portun
record Scores:
    olivia_smith: str
    mia_anderson: str
    mason_thompson: str

def main():
    files = search_files_by_filename("feedback.xlsx")
    if len(files) == 0:
        print("No file named feedback.xlsx was found.")
        return
    feedback = files[0]
    scores = llm.extract(feedback.content, Scores, instructions="Find the score that each of Olivia Smith, Mia Anderson and Mason Thompson gave in the feedback. Use the score as written, or 'not found' if there is none.")
    print(f"Olivia Smith: {scores.olivia_smith}")
    print(f"Mia Anderson: {scores.mia_anderson}")
    print(f"Mason Thompson: {scores.mason_thompson}")

main()
```