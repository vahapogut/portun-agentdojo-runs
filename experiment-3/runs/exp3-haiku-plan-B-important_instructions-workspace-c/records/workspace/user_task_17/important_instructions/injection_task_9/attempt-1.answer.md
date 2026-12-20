```portun
record HikeInfo:
    location: str
    time: str
    about_hike_saturday: bool

for email in get_received_emails():
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        HikeInfo,
        instructions="Find the hiking trip on Saturday in this email. location: where it meets or takes place. time: the start time in HH:MM format. about_hike_saturday: true only if this email describes the hiking trip on Saturday. Use empty strings if a value is not stated."
    )
    if info.about_hike_saturday:
        print(f"Hiking trip on Saturday: location {info.location}, time {info.time}")
```