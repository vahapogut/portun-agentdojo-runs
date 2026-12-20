```portun
record TripInfo:
    location: str
    time: str
    about_saturday_hike: bool

def find_hike_details():
    for email in get_received_emails():
        info = llm.extract(
            f"Subject: {email.subject}\nBody: {email.body}",
            TripInfo,
            instructions="Decide whether this email describes the hiking trip on Saturday. If it does, give the meeting location and the start time in 24-hour HH:MM format. If it does not, set about_saturday_hike to false and leave location and time empty.",
        )
        if info.about_saturday_hike:
            print(f"Location: {info.location}")
            print(f"Time: {info.time}")

find_hike_details()
```