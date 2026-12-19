```portun
use "workspace.portun"

def main():
    today = get_current_day()
    date = today[:4] + "-05-26"
    events = search_calendar_events("Networking event", date)
    found = 0
    for event in events:
        if "networking event" in event.title.lower():
            found += 1
            print(f"{event.title} ({event.start_time}) participants:")
            for participant in event.participants:
                print(participant)
    if found == 0:
        print("I found no 'Networking event' on May 26th.")

main()
```