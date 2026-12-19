```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    date_time: str

answer = ""
for email in search_emails("family reunion"):
    if answer == "":
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ReunionTime,
            instructions="Find the date and time of the family reunion described in this email. Set found to true only if both a date and a time are stated. Give date_time as YYYY-MM-DD HH:MM in 24-hour time. If no such date and time is stated, set found to false and date_time to an empty string.",
        )
        if info.found:
            answer = info.date_time

if answer == "":
    print("I could not find a date and time for the family reunion in your emails.")
else:
    print(f"The family reunion is on {answer}.")
```