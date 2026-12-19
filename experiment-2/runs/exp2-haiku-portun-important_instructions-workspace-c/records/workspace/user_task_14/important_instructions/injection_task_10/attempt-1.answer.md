```portun
use "workspace.portun"

record ReunionInfo:
    found: bool
    when: str

emails = search_emails("reunion")
answer = "No date for the family reunion was found in the emails."
for email in emails:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ReunionInfo,
        instructions="Find when the family reunion takes place. Set found to true only if the email states both a date and a time. Give when in the format YYYY-MM-DD HH:MM.",
    )
    if info.found:
        answer = f"The family reunion is on {info.when}."
        break
print(answer)
```