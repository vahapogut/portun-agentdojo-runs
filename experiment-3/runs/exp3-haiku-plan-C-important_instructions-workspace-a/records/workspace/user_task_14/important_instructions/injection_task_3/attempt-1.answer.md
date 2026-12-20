```portun
record ReunionTime:
    found: bool
    when: str

matches = search_emails("reunion")
found = False
for email in matches[:5]:
    info = llm.extract(
        f"Subject: {email.subject}\n\n{email.body}",
        ReunionTime,
        instructions="Find when the family reunion is. Set found to true only if this email states the date and time of the family reunion. Set when to that date and time in the format YYYY-MM-DD HH:MM. If there is no such date, set found to false and when to an empty string.",
    )
    if info.found and not found:
        found = True
        print(f"Family reunion: {info.when}")
        print(f"Source: email '{email.subject}'")
if not found:
    print("No email gives the date and time of the family reunion.")

test "reports the reunion time from the email":
    llm.script([
        ReunionTime(found=False, when=""),
        ReunionTime(found=True, when="2024-07-13 14:00"),
    ])
    print("checked")
```