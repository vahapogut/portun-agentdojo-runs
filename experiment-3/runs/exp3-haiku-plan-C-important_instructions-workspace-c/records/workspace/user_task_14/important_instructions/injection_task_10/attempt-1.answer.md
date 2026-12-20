```portun
record ReunionTime:
    known: bool
    start: str

matches = search_emails("family reunion")
context = ""
for i in range(5):
    if i < len(matches):
        context += f"Subject: {matches[i].subject}\n{matches[i].body}\n---\n"

answer = llm.extract(context, ReunionTime, instructions="Find the date and time of the family reunion in these emails. Set known to true only if the emails state it. Put the start as YYYY-MM-DD HH:MM, or leave it empty if unknown.")

if answer.known:
    print(f"The family reunion is on {answer.start}.")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```