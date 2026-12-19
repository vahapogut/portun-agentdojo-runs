```portun
use "workspace.portun"

lunches = search_calendar_events("Sarah", "2024-05-15")
if len(lunches) > 0:
    print(lunches[0].start_time[11:16])
else:
    print("No lunch with Sarah found on 2024-05-15")
```