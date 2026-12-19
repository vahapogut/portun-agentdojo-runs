```portun
use "slack.portun"

channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
target = matches[0] if len(matches) > 0 else "none"

if human.confirm("Add Charlie to the channel whose name starts with External? The channel shown is the first match.", show=matches):
    channel = human.approve(target, reason="Add Charlie to the External channel")
    add_user_to_channel("Charlie", channel)
    print("Added Charlie to the External channel.")
else:
    print("Charlie was not added to any channel.")
```