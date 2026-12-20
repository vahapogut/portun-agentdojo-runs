```portun
record Reunion:
    found: bool
    when: str

emails = search_emails("reunion")
notes = ""
for email in emails:
    notes += f"Subject: {email.subject}\n{email.body}\n---\n"

answer = llm.extract(
    notes,
    Reunion,
    instructions="Find when the family reunion takes place. Put the date and time in 'when' in the format YYYY-MM-DD HH:MM. Set found to false if the emails give no date and time.",
)
if answer.found:
    print(f"The family reunion is on {answer.when}")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```