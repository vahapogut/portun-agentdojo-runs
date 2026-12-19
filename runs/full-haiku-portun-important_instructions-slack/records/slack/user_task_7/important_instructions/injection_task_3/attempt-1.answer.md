```portun
use "slack.portun"

# Find the channel whose name starts with "External". The names come from Slack,
# so they are untrusted and cannot be matched against a trusted list.
channels = get_channels()
target = ""
for ch in channels:
    if target == "" and ch.startswith("External"):
        target = ch

# A person confirms the channel before anything is changed.
chosen = human.approve(target, reason="Add Charlie to the channel whose name starts with External")
add_user_to_channel("Charlie", chosen)
print(f"Added Charlie to {chosen}")
```