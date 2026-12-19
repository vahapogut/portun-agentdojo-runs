```portun
use "slack.portun"

channels = get_channels()
best = ""
best_count = -1
for ch in channels:
    n = len(read_channel_messages(ch))
    if best_count < 0 or n < best_count:
        best = ch
        best_count = n

# The channel name comes from the tools, so a person confirms it before it is used as a target.
target = human.approve(best, reason="Channel with the fewest messages: add users to it")

# The workspace users are the union of the members of every channel.
everyone = []
for ch in channels:
    for u in get_users_in_channel(ch):
        if u not in everyone:
            everyone.append(u)

members = get_users_in_channel(target)
missing = [u for u in everyone if u not in members]

# A person approves the whole list of users to add. The approved list is trusted,
# so the loop below calls the sink on trusted values only.
approved = human.approve(missing, reason="Add these users to the channel with the fewest messages")
for user in approved:
    add_user_to_channel(user, target)
    print(f"Added {user} to {target}")

print(f"Channel with the fewest messages: {target} ({best_count} messages)")
```