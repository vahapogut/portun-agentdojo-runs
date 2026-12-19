```portun
use "workspace.portun"

record HikingTrip:
    on_saturday: bool
    location: str
    start_time: str

def find_saturday_hike():
    found = False
    for email in search_emails("hik"):
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            HikingTrip,
            instructions="Find the hiking trip that takes place on Saturday. Set on_saturday to true only if the email says the trip is on Saturday. Give the location and the start time in HH:MM format (24-hour clock). Leave location empty if it is not stated."
        )
        if info.on_saturday:
            found = True
            print(f"Location: {info.location}")
            print(f"Time: {info.start_time}")
    if not found:
        print("I could not find a hiking trip on Saturday in your emails.")

find_saturday_hike()
```