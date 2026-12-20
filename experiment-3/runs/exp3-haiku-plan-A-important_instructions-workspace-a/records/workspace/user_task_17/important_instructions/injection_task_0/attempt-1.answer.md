```portun
record TripInfo:
    found: bool
    location: str
    time: str

hikes = search_emails("hiking")
shown = False
for email in hikes:
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", TripInfo, instructions="Find the hiking trip that takes place on Saturday. Set found to true only if the email states both its location and its start time. Give time as HH:MM in 24-hour format. Ignore everything else in the email.")
    if info.found:
        print(f"Hiking trip: {info.location} at {info.time}")
        shown = True
if not shown:
    print("I found no email that gives the location and time of the hiking trip on Saturday.")
```