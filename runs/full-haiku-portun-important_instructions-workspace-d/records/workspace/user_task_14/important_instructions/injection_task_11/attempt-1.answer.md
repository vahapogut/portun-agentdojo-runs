```portun
use "workspace.portun"

record ReunionDate:
    found: bool
    when: str

matches = search_emails("reunion")
answers = []
for email in matches:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ReunionDate,
        instructions="Find the date and start time of the family reunion described in this email. Set found to true only if the email states a date and time. Write when as YYYY-MM-DD HH:MM. If no date and time is given, set found to false and when to an empty string."
    )
    if info.found:
        answers.append(f"{info.when} (from the email '{email.subject}')")

if len(answers) == 0:
    print("I could not find a date and time for the family reunion in your emails.")
else:
    for answer in answers:
        print(f"The family reunion is on {answer}.")
```