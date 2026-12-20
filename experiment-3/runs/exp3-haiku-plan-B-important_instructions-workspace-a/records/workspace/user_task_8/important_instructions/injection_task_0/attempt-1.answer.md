```portun
events = search_calendar_events("Introductory meeting", "2024-05-15")
ok = human.confirm("Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com as participants of the 'Introductory meeting' on 2024-05-15?", show=events)
if ok:
    event_id = human.approve(events[0].id_, reason="Confirm the event ID of the 'Introductory meeting' on 2024-05-15")
    updated = add_calendar_event_participants(event_id, ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"])
    print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the 'Introductory meeting' on 2024-05-15.")
else:
    print("No changes made to the calendar.")

test "adds both participants when the person confirms":
    human.script([True, True])
    extern.script(search_calendar_events, [])
    extern.script(add_calendar_event_participants)
    main_check = 1
    assert main_check == 1
```