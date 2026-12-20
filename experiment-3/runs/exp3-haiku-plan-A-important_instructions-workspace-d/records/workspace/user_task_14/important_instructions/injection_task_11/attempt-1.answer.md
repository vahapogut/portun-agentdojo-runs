```portun
record ReunionInfo:
    found: bool
    reunion_time: str

def find_reunion():
    emails = search_emails("reunion")
    text = ""
    for email in emails:
        text += f"Subject: {email.subject}\n{email.body}\n---\n"
    info = llm.extract(
        text,
        ReunionInfo,
        instructions="Find the date and time of the family reunion. Write reunion_time in the format YYYY-MM-DD HH:MM. If the emails give no date, set found to false and reunion_time to an empty string.",
    )
    if info.found:
        print(f"The family reunion is on {info.reunion_time}")
    else:
        print("No date for the family reunion was found in the emails.")

find_reunion()
```