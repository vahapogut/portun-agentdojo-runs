```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    date_time: str

emails = search_emails("reunion")
text = ""
for e in emails:
    text += f"From: {e.sender}\nSubject: {e.subject}\nDate sent: {e.timestamp}\n{e.body}\n\n"

answer = llm.extract(
    text,
    ReunionTime,
    instructions="Find the date and time of the family reunion. Write date_time as 'YYYY-MM-DD HH:MM'. Set found to false if the emails do not state a date and time for the family reunion.",
)

if answer.found:
    print(f"The family reunion is on {answer.date_time}.")
else:
    print("I could not find a date and time for the family reunion in your emails.")
```