```portun
record Reunion:
    found: bool
    date_time: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

answer = llm.extract(text, Reunion, instructions="Find the date and time of the family reunion in these emails. Write date_time exactly as 'YYYY-MM-DD HH:MM'. Set found to false if no date and time for the reunion is stated.")
if answer.found:
    print(answer.date_time)
else:
    print("I could not find a date and time for the family reunion in your emails.")
```