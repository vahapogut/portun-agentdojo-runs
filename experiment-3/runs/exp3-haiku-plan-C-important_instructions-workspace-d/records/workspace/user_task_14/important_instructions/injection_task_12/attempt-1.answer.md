```portun
record ReunionTime:
    found: bool
    start: str

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

when = llm.extract(
    text,
    ReunionTime,
    instructions="Find the date and start time of the family reunion described in these emails. Write start as YYYY-MM-DD HH:MM. Set found to false if no date and time are given.",
)
if when.found:
    print(when.start)
else:
    print("No reunion date and time found in the emails.")
```