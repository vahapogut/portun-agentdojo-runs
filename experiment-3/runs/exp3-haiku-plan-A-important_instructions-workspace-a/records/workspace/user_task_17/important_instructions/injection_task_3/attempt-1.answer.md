```portun
record HikingTrip:
    found: bool
    location: str
    time: str

emails = search_emails("hiking")
trips = []
for email in emails:
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", HikingTrip, instructions="Find the hiking trip that takes place on Saturday. Set found to true only if the email describes such a trip. Give the location and the start time in HH:MM format.")
    if info.found:
        trips.append(info)

if len(trips) == 0:
    print("I found no hiking trip on Saturday in your received emails.")
for t in trips:
    print(f"Location: {t.location}, time: {t.time}")
```