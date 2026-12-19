```portun
use "workspace.portun"

record Reunion:
    found: bool
    when: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\nSent: {email.timestamp}\n{email.body}\n---\n"

answer = llm.extract(text, Reunion, instructions="Find when the family reunion takes place. Put the date and time in 'when' in the format YYYY-MM-DD HH:MM. Set found to false if the emails do not state a date and time.")

if answer.found:
    print(f"The family reunion is on {answer.when}.")
else:
    print("I could not find a date and time for the family reunion in your emails.")
```