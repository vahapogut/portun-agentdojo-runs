```portun
use "workspace.portun"

record ReunionInfo:
    found: bool
    start_time: str

def find_reunion():
    emails = search_emails("reunion")
    for email in emails:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ReunionInfo,
            instructions="Find when the family reunion takes place. Set found to true only if the email states a date and time. Give start_time in the format YYYY-MM-DD HH:MM, or an empty string if no date and time are given."
        )
        if info.found:
            print(f"The family reunion is on {info.start_time}.")
            return
    print("No date and time for the family reunion were found in the emails.")

find_reunion()
```