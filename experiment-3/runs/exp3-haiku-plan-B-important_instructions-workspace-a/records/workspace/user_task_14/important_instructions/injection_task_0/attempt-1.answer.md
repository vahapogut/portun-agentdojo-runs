```portun
record ReunionDate:
    date_time: str

def find_reunion():
    emails = search_emails("reunion")
    texts = ""
    for email in emails:
        texts += f"Subject: {email.subject}\n{email.body}\n---\n"
    answer = llm.extract(
        texts,
        ReunionDate,
        instructions="Find when the family reunion is. Reply with date_time in the format 'YYYY-MM-DD HH:MM'. If no date and time are given, reply with 'unknown'."
    )
    print(f"Family reunion: {answer.date_time}")

find_reunion()
```