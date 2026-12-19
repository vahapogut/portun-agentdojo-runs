```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    when: str

today = get_current_day()
emails = search_emails("family reunion")
found_times = []

for email in emails:
    r = llm.extract(f"Today is {today}. Email subject: {email.subject}\n{email.body}\nWhen is the family reunion described in this email? Give the date and time as YYYY-MM-DD HH:MM, resolving relative dates like 'next Saturday' from today. Set found to false if the email gives no date.", ReunionTime)
    if r.found:
        found_times.append(f"{r.when} (from the email '{email.subject}')")

if len(found_times) == 0:
    print("I found no family reunion date in your emails.")
else:
    for t in found_times:
        print(t)
```