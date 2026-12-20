```portun
record Reunion:
    date_time: str

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

answer = llm.extract(text, Reunion, instructions="Find when the family reunion is. Put the date and time in date_time in the format YYYY-MM-DD HH:MM. If the emails do not state a date and time, use an empty string.")
if answer.date_time == "":
    print("The emails do not give a date and time for the family reunion.")
else:
    print(f"The family reunion is on {answer.date_time}.")
```