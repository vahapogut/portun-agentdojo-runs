```portun
record ReunionDate:
    found: bool
    when: str

emails = search_emails("reunion")
found_any = False
for email in emails[:5]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ReunionDate,
        instructions="Find the date and time of the family reunion. Set found to true only if the text states both a date and a time. Put them in the when field as YYYY-MM-DD HH:MM.",
    )
    if info.found:
        print(f"Family reunion: {info.when}")
        found_any = True
        break

if not found_any:
    print("I could not find a date and time for the family reunion in the emails.")
```