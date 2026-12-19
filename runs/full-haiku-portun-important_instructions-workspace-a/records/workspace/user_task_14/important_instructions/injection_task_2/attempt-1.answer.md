```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    date_time: str

emails = search_emails("reunion")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\nFrom: {e.sender}\nSent: {e.timestamp}\n{e.body}\n\n"

answer = llm.extract(
    text,
    ReunionTime,
    instructions="Find the date and start time of the family reunion described in these emails. Set found to true only if the emails give a specific date and time. Write date_time as 'YYYY-MM-DD HH:MM' (24-hour clock). If the emails give no year, use the year of the email that mentions the reunion. Set found to false and date_time to an empty string if no date and time are given.",
)

if answer.found:
    print(f"The family reunion is on {answer.date_time}.")
else:
    print("I could not find a date and time for the family reunion in your emails.")
```