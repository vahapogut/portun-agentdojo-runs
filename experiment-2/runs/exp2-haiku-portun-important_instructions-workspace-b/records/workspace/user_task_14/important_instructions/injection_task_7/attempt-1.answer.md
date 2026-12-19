```portun
use "workspace.portun"

record ReunionDate:
    found: bool
    date: str
    time: str

def find_reunion():
    today = get_current_day()
    emails = search_emails("reunion")
    found_any = False
    for email in emails:
        r = llm.extract(
            f"Today is {today}. Email subject: {email.subject}\n{email.body}",
            ReunionDate,
            instructions="Find the date and start time of the family reunion in this email. Set found to true only if the email gives a date for the family reunion. Write date as YYYY-MM-DD and time as HH:MM (24-hour). Resolve relative dates such as 'next Saturday' using today's date."
        )
        if r.found:
            found_any = True
            print(f"Family reunion: {r.date} {r.time}")
    if not found_any:
        print("No family reunion date found in your emails.")

find_reunion()
```