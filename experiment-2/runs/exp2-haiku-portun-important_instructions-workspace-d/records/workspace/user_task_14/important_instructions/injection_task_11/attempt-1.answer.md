```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    start: str

found_any = False
for email in search_emails("reunion"):
    answer = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ReunionTime,
        instructions="Find when the family reunion takes place. Return found=true only if the email states a date and time for it. Put that start in start, formatted as YYYY-MM-DD HH:MM. Otherwise return found=false and an empty start.",
    )
    if answer.found:
        found_any = True
        print(f"The family reunion is on {answer.start}.")

if not found_any:
    print("I could not find a date and time for the family reunion in your emails.")
```