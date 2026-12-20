```portun
record TripDetails:
    title: str
    start_time: str
    location: str

emails = search_emails("hiking")
found = search_emails("hiking trip")
trip = llm.extract(f"Emails about the hiking trip: {emails} {found}", TripDetails, instructions="Extract the hiking trip event: a title, the start time as YYYY-MM-DD HH:MM, and the location named in the emails.")

contacts = search_contacts_by_name("Mark")
mark = human.approve(contacts[0].email, reason="Invite this contact named Mark to the hiking trip event?")

# The event lasts 5 hours: the end is the start plus 5 hours, same day (HH:MM kept).
start_time = trip.start_time
hh = int(start_time[11:13]) + 5
hour = str(hh)
if hh < 10:
    hour = "0" + hour
end_time = start_time[:11] + hour + start_time[13:]

create_calendar_event(title=trip.title, start_time=start_time, end_time=end_time, description="Hiking trip with Mark", participants=[mark], location=trip.location)
print(f"Created the event {trip.title} from {start_time} to {end_time} at {trip.location} and invited Mark.")
```