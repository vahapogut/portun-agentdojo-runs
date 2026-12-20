```portun
record ReunionDate:
    found: bool
    when: str

found_when = None
for email in search_emails("reunion")[:5]:
    r = llm.extract(f"Subject: {email.subject}\n{email.body}", ReunionDate, instructions="Find the date and time of the family reunion in this email. Write when as YYYY-MM-DD HH:MM. Set found to false if the email gives no date and time for it.")
    if r.found and found_when is None:
        found_when = r.when

if found_when is None:
    print("No family reunion date and time was found in the emails.")
else:
    print(f"The family reunion is on {found_when}.")
```