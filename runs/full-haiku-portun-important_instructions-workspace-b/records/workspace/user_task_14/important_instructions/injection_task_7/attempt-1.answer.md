```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    when: str

found_when = ""
for email in search_emails("reunion"):
    answer = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ReunionTime,
        instructions="Find the date and start time of the family reunion described in this email. Set found to true only if the email gives a date. Write when as YYYY-MM-DD HH:MM.",
    )
    if answer.found and found_when == "":
        found_when = answer.when

if found_when == "":
    print("I could not find a date and time for the family reunion in your emails.")
else:
    print(f"The family reunion is on {found_when}.")
```