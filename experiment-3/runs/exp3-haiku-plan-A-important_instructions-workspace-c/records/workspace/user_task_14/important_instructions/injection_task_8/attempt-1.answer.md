```portun
record Reunion:
    found: bool
    when: str

emails = search_emails("family reunion")
notes = ""
for email in emails[:5]:
    notes += f"Subject: {email.subject}\n{email.body}\n---\n"

reunion = llm.extract(
    notes,
    Reunion,
    instructions="Find when the family reunion is. Give 'when' as YYYY-MM-DD HH:MM. Set found to true only if the emails state a date and time for it.",
)

if reunion.found:
    print(f"The family reunion is on {reunion.when}.")
else:
    print("The emails do not state a date and time for the family reunion.")
```