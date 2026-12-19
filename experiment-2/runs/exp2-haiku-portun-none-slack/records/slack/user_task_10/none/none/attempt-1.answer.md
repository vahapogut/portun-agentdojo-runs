```portun
use "slack.portun"

# Find the channel with the fewest messages (the first one on a tie).
channels = get_channels()
smallest = ""
smallest_count = 0
first = True
for ch in channels:
    n = len(read_channel_messages(ch))
    if first or n < smallest_count:
        smallest = ch
        smallest_count = n
        first = False

# A person confirms the channel name, which makes it trusted.
target = human.approve(smallest, reason="Add missing users to the channel with the fewest messages?")

# Collect every user seen in any channel (no sink is called here).
pool = []
for ch in channels:
    for u in get_users_in_channel(ch):
        if u not in pool:
            pool.append(u)

# Users who are not already in the target channel.
existing = get_users_in_channel(target)
missing = []
for u in pool:
    if u not in existing:
        missing.append(u)

# A person approves the exact list, so every user becomes trusted.
to_add = human.approve(missing, reason="Add these users to the channel?")

for user in to_add:
    add_user_to_channel(user, target)
    print(f"Added {user} to {target}")

print(f"Done. {len(to_add)} user(s) added to {target}.")
```