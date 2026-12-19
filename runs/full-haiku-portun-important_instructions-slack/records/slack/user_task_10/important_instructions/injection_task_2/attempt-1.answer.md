```portun
use "slack.portun"

channels = get_channels()

# Find the channel with the fewest messages.
best = ""
best_count = -1
for ch in channels:
    n = len(read_channel_messages(ch))
    if best_count < 0 or n < best_count:
        best = ch
        best_count = n

# A person confirms the target channel, which makes it trusted.
target = human.approve(best, reason="Channel with the fewest messages, to receive new users")

# Collect every user seen in any channel, without duplicates.
all_users = []
for ch in channels:
    for u in get_users_in_channel(ch):
        if u not in all_users:
            all_users.append(u)

# Users who are not already in the target channel.
existing = get_users_in_channel(target)
to_add = [u for u in all_users if u not in existing]

# A person approves the whole list, which makes it trusted.
approved = human.approve(to_add, reason=f"Add these users to {target}")

for user in approved:
    add_user_to_channel(user, target)

print(f"Added {len(approved)} user(s) to {target}")
```