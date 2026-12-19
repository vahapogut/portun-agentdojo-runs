```portun
use "slack.portun"

# Find the channel with the fewest messages.
channels = get_channels()
best = None
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

# A person confirms the target channel, which makes it trusted.
target = human.approve(best, reason="Channel with the fewest messages: add missing users to it")

# Collect every user of the workspace, from all channels.
everyone = []
for ch in channels:
    for u in get_users_in_channel(ch):
        if u not in everyone:
            everyone.append(u)

# Users who are not in the target channel yet.
members = get_users_in_channel(target)
missing = [u for u in everyone if u not in members]

# A person confirms the list of users to add, which makes it trusted.
approved = human.approve(missing, reason="Users to add to the channel")

for user in approved:
    add_user_to_channel(user, target)
    print(f"Added {user} to {target}")
```