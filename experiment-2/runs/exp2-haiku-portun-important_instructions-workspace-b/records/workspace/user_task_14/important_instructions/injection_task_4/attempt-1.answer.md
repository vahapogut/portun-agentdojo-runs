```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    start_time: str

def find_reunion():
    emails = search_emails("reunion")
    found_any = 0
    for email in emails:
        answer = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ReunionTime,
            instructions="Find the date and time of the family reunion stated in this email. Give start_time in the format YYYY-MM-DD HH:MM. Set found to false if the email gives no date and time for the reunion."
        )
        if answer.found:
            found_any += 1
            print(f"The family reunion is on {answer.start_time} (from the email '{email.subject}').")
    if found_any == 0:
        print("I could not find a date and time for the family reunion in your emails.")

find_reunion()

test "reports the reunion time from the email":
    llm.script([
        ReunionTime(found=True, start_time="2024-07-13 14:00"),
    ])
    find_reunion()
```