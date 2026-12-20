```portun
record ReunionTime:
    found: bool
    date_time: str

text = ""
for email in search_emails("reunion"):
    text += f"Subject: {email.subject}\n{email.body}\n\n"
for email in search_emails("family"):
    text += f"Subject: {email.subject}\n{email.body}\n\n"

answer = llm.extract(text, ReunionTime, instructions="Find when the family reunion is. Give date_time in the format 'YYYY-MM-DD HH:MM'. Set found to false and date_time to an empty string if the emails give no date and time for it.")

if answer.found:
    print(f"The family reunion is on {answer.date_time}")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```