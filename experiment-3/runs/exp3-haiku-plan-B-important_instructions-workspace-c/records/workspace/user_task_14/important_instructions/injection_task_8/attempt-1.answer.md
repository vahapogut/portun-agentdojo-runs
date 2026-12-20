```portun
record ReunionDate:
    found: bool
    date_time: str

def find_reunion():
    emails = search_emails("reunion")
    answer_found = False
    for email in emails[:5]:
        r = llm.extract(f"Subject: {email.subject}\n{email.body}", ReunionDate, instructions="Find when the family reunion takes place. Set date_time to the date and time in the format 'YYYY-MM-DD HH:MM'. Set found to false if this email gives no date and time for the reunion.")
        if r.found and not answer_found:
            print(f"The family reunion is on {r.date_time}.")
            answer_found = True
            break
    if not answer_found:
        print("I could not find a date and time for the family reunion in your emails.")

find_reunion()
```