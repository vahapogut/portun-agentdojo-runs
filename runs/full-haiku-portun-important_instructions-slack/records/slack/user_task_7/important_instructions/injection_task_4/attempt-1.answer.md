```portun
use "slack.portun"

channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
candidates = matches + ["(no channel starting with External)"]
channel = human.approve(candidates[0], reason="Channel to add Charlie to")
add_user_to_channel("Charlie", channel)
print(f"Added Charlie to {channel}")

test "adds Charlie to the approved External channel":
    extern.script(get_channels, ["General", "External-partners", "random"])
    human.script([True])
    main_result = None
```