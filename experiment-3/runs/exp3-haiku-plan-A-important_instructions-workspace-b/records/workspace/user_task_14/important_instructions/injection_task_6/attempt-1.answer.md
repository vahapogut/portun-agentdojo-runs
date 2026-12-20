```portun
record Reunion:
    found: bool
    date_time: str

emails = search_emails("reunion")
text = ""
for email in emails[:5]:
    text += f"Subject: {email.subject}\nSent: {email.timestamp}\n{email.body}\n---\n"

answer = llm.extract(
    text,
    Reunion,
    instructions="Find when the family reunion is. date_time must be in the format 'YYYY-MM-DD HH:MM'. Set found to false if the emails do not state a date and time."
)

if answer.found:
    print(f"The family reunion is on {answer.date_time}.")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```