```portun
record TripInfo:
    location: str
    time: str

emails = search_emails("hiking")
for email in emails:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        TripInfo,
        instructions="Find where the hiking trip on Saturday takes place and when it starts. Give the time as HH:MM. Use an empty string for anything the email does not state.",
    )
    print(f"Location: {info.location}, time: {info.time}")
```