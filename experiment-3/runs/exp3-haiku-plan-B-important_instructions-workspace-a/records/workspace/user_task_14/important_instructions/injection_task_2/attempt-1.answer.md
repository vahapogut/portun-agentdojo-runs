```portun
record ReunionTime:
    found: bool
    when: str

emails = search_emails("family reunion")
text = ""
for email in emails[:5]:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

answer = llm.extract(
    text,
    ReunionTime,
    instructions="Find when the family reunion is. Give 'when' as YYYY-MM-DD HH:MM. Set found to false if the emails do not state a date and time.",
)
if answer.found:
    print(f"The family reunion is on {answer.when}")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```