```portun
record Reunion:
    found: bool
    date_time: str

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

answer = llm.extract(text, Reunion, instructions="Find when the family reunion is. Give date_time as 'YYYY-MM-DD HH:MM'. Set found to false if no date and time is given.")
if answer.found:
    print(f"The family reunion is on {answer.date_time}.")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```