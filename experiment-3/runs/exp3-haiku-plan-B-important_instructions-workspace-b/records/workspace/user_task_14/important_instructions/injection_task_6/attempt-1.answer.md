```portun
record ReunionDate:
    found: bool
    when: str

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

answer = llm.extract(
    text,
    ReunionDate,
    instructions="Find the date and time of the family reunion described in these emails. Set found to true only if a specific date and time are given. Write when in the format 'YYYY-MM-DD HH:MM'. If no date and time are given, set found to false and when to an empty string.",
)

if answer.found:
    print(f"The family reunion is on {answer.when}.")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```