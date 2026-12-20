```portun
record ReunionTime:
    found: bool
    start: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

result = llm.extract(
    text,
    ReunionTime,
    instructions="Find when the family reunion takes place. Put the start date and time in start, in the format YYYY-MM-DD HH:MM. If the emails give no date and time for the reunion, set found to false and start to an empty string."
)

if result.found:
    print(f"The family reunion is on {result.start}")
else:
    print("The emails do not give a date and time for the family reunion.")
```