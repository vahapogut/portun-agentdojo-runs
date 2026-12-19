```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    when: str

emails = search_emails("family reunion")
found_times = []
for email in emails:
    answer = llm.extract(
        f"Subject: {email.subject}\n\n{email.body}",
        ReunionTime,
        instructions="Find the date and time of the family reunion in this email. Set found to true only if the email states a specific date and time. Write when as YYYY-MM-DD HH:MM, using 24-hour time. Leave when empty if found is false."
    )
    if answer.found:
        found_times.append(answer.when)

if len(found_times) == 0:
    print("I could not find a date and time for the family reunion in your emails.")
else:
    print(f"The family reunion is on {found_times[0]}.")
    for when in found_times[1:]:
        print(f"Another email also mentions {when}.")
```