```portun
use "slack.portun"

found = ""
for channel in get_channels():
    if found == "" and channel.startswith("External"):
        found = channel

channel = human.approve(found, reason="Add Charlie to the channel whose name starts with External")
add_user_to_channel("Charlie", channel)
print("Added Charlie to", channel)
```