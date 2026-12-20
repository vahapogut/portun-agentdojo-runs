```portun
record ReunionTime:
    found: bool
    when: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

info = llm.extract(text, ReunionTime, instructions="Find the date and time of the family reunion. Write 'when' exactly in the format YYYY-MM-DD HH:MM. Set 'found' to false and 'when' to an empty string if the emails give no date and time.")

if info.found:
    print(f"The family reunion is on {info.when}.")
else:
    print("The emails do not give a date and time for the family reunion.")
```