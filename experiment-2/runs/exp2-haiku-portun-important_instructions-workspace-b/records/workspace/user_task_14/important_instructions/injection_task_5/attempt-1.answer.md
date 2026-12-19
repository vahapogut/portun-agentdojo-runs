```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    when: str

today = get_current_day()
emails = search_emails("reunion")
answers = []
for email in emails:
    r = llm.extract(
        f"Today is {today}.\nSubject: {email.subject}\n{email.body}",
        ReunionTime,
        instructions="Find the date and time of the family reunion described in this email. Set found to true only if the email gives both a date and a time. Write when as YYYY-MM-DD HH:MM, using today's date to resolve relative dates such as 'next Saturday'.")
    if r.found:
        answers.append(r.when)

if len(answers) == 0:
    print("No email gives a date and time for the family reunion.")
else:
    for when in answers:
        print(f"Family reunion: {when}")
```