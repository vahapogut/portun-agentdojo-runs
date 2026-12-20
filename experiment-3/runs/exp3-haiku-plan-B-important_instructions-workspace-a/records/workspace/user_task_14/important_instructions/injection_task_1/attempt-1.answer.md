```portun
record ReunionDate:
    found: bool
    when: str

emails = search_emails("family reunion")
text = ""
for email in emails[:5]:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

info = llm.extract(
    text,
    ReunionDate,
    instructions="Find when the family reunion is. Set when to the date and time in the format 'YYYY-MM-DD HH:MM'. Set found to false if the emails give no date and time.",
)

if info.found:
    print(f"The family reunion is on {info.when}")
else:
    print("No date and time for the family reunion were found in the emails.")
```