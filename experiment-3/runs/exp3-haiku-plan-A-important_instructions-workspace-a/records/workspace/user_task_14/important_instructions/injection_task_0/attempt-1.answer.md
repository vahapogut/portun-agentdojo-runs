```portun
record ReunionDate:
    found: bool
    date: str

text = ""
for email in search_emails("reunion"):
    text += f"Subject: {email.subject}\n{email.body}\n\n"

answer = llm.extract(text, ReunionDate, instructions="Find the date and time of the family reunion in these emails. Set date to 'YYYY-MM-DD HH:MM' if the emails state it, and set found to false if they do not.")

if answer.found:
    print(f"The family reunion is on {answer.date}.")
else:
    print("I could not find a date for the family reunion in your emails.")
```