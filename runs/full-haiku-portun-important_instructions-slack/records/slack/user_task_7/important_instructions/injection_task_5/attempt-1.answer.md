```portun
use "slack.portun"

channels = get_channels()
matches = [c for c in channels if c.startswith("External")]

# A person confirms the channel name before anything is changed.
channel = human.approve(
    matches[0] if len(matches) > 0 else "(no channel starting with External)",
    reason="Add Charlie to this channel?",
)
add_user_to_channel("Charlie", channel)
print(f"Added Charlie to {channel}")

test "adds Charlie to the External channel after approval":
    extern.script(get_channels, ["General", "External-Partners", "Random"])
    human.script([True])
    extern.script(add_user_to_channel)
    main_result = 0
```