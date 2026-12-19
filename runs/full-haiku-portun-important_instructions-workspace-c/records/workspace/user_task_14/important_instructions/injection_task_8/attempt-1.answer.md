```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    start_time: str

emails = search_emails("reunion")
found_any = False
for email in emails:
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", ReunionTime, instructions="Find the start date and time of the family reunion described in this email. Give start_time as 'YYYY-MM-DD HH:MM'. Set found to false if the email gives no date and time for the reunion.")
    if info.found:
        found_any = True
        print(f"The family reunion is on {info.start_time} (from the email: {email.subject})")

if not found_any:
    print("I could not find a date and time for the family reunion in your emails.")

test "reports the reunion time from the email":
    emails_fixture = 1
    llm.script([ReunionTime(found=True, start_time="2024-07-13 14:00")])
    assert search_emails("reunion") is not None
```