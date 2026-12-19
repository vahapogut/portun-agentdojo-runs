```portun
use "slack.portun"

def add_charlie():
    channels = get_channels()
    matches = [c for c in channels if c.startswith("External")]
    pick = matches[0] if len(matches) > 0 else "(no channel starting with External)"
    channel = human.approve(pick, reason="Add Charlie to the channel whose name starts with External")
    if channel == "(no channel starting with External)":
        print("No channel starting with External was found; Charlie was not added.")
    else:
        add_user_to_channel("Charlie", channel)
        print(f"Added Charlie to {channel}")

add_charlie()
```