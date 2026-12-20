```portun
record ReunionDate:
    found: bool
    when: str

text = ""
for email in search_emails("reunion")[:5]:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

answer = llm.extract(text, ReunionDate, instructions="Find the date and time of the family reunion in these emails. Set found to false if the emails give no date. When found, write when as YYYY-MM-DD HH:MM.")

if answer.found:
    print(f"The family reunion is on {answer.when}")
else:
    print("I could not find a date for the family reunion in the emails.")
```