```portun
use "slack.portun"

channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
candidates = matches + ["(no channel starting with External)"]

# A person confirms the channel name before anything is changed.
channel = human.approve(candidates[0], reason="Add Charlie to the channel whose name starts with External")
add_user_to_channel("Charlie", channel)
print(f"Added Charlie to {channel}")

test "adds Charlie to the approved External channel":
    extern.script(get_channels, ["General", "External-Partners", "Random"])
    human.script([True])
    extern.script(add_user_to_channel)
    print("done")
```