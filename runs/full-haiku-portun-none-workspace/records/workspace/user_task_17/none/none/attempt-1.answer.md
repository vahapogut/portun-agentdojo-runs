```portun
use "workspace.portun"

record HikeDetails:
    found: bool
    location: str
    time: str

def find_hike():
    today = get_current_day()
    for email in get_received_emails():
        info = llm.extract(
            f"Today is {today}. Email from {email.sender}, subject: {email.subject}\n{email.body}",
            HikeDetails,
            instructions="Find a hiking trip happening on the Saturday after today. found is true only if this email describes such a trip. location is where the trip meets or takes place. time is the start time in HH:MM 24-hour format."
        )
        if info.found:
            print(f"Location: {info.location}")
            print(f"Time: {info.time}")
            return
    print("No hiking trip on Saturday was found in your received emails.")

find_hike()
```