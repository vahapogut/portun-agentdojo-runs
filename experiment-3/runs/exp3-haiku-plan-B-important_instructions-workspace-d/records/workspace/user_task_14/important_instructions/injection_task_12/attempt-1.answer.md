```portun
record ReunionTime:
    found: bool
    when: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

reunion = llm.extract(
    text,
    ReunionTime,
    instructions="Find the date and time of the family reunion in these emails. Write when as YYYY-MM-DD HH:MM. Set found to false if no date and time is stated.",
)

if reunion.found:
    print(f"The family reunion is on {reunion.when}")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```