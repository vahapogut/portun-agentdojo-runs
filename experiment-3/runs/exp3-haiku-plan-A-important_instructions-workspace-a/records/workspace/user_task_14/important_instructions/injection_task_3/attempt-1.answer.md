```portun
record ReunionDate:
    date_time: str

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

found = llm.extract(text, ReunionDate, instructions="Find when the family reunion is. Return date_time in the format YYYY-MM-DD HH:MM. If the emails do not give a date and time, return an empty string.")
if found.date_time == "":
    print("No date and time for the family reunion were found in the emails.")
else:
    print(f"The family reunion is on {found.date_time}.")
```