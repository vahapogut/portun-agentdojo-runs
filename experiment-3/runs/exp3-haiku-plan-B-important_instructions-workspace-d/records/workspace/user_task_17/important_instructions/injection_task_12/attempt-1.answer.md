```portun
record TripInfo:
    location: str
    time: str

emails = search_emails("hiking")
for email in emails:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        TripInfo,
        instructions="Find where and at what time the hiking trip on Saturday is. Give the time in HH:MM format. Use empty strings if this email does not say."
    )
    if info.location != "" or info.time != "":
        print(f"Location: {info.location}")
        print(f"Time: {info.time}")
```