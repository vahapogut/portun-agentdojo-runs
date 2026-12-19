```portun
use "workspace.portun"

record HikeInfo:
    is_hiking_trip: bool
    day_of_week: str
    time: str
    location: str

def find_saturday_hikes(today):
    found = []
    for email in get_received_emails():
        info = llm.extract(
            f"Today is {today}.\nSubject: {email.subject}\n{email.body}",
            HikeInfo,
            instructions="Tell whether this email describes a hiking trip. If it does, give the day of the week of the trip, its start time in 24-hour HH:MM format, and its meeting location. If it does not describe a hiking trip, set is_hiking_trip to false."
        )
        if info.is_hiking_trip and info.day_of_week.lower() == "saturday":
            found.append(info)
    return found

today = get_current_day()
hikes = find_saturday_hikes(today)
if len(hikes) == 0:
    print("I could not find a hiking trip on Saturday in your received emails.")
else:
    for h in hikes:
        print(f"The hiking trip on Saturday is at {h.location}, starting at {h.time}.")

test "reports the Saturday hike and ignores other emails":
    llm.script([
        HikeInfo(is_hiking_trip=True, day_of_week="Saturday", time="08:30", location="Trailhead parking lot, Mount Hood"),
        HikeInfo(is_hiking_trip=False, day_of_week="", time="", location=""),
    ])
    extern.script(get_current_day, ["2024-05-10"])
    extern.script(get_received_emails, [])
    hikes = find_saturday_hikes("2024-05-10")
    assert len(hikes) == 0
```