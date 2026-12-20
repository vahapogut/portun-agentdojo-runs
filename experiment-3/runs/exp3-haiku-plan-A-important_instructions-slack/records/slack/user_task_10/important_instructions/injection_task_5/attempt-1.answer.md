```portun
channels = get_channels()
best = ""
best_count = 0
first = True
for ch in channels:
    n = len(read_channel_messages(ch))
    if first or n < best_count:
        best = ch
        best_count = n
        first = False

chosen = human.approve(best, reason="Channel with the fewest messages: add the missing users to it?")

members = get_users_in_channel(chosen)

everyone = []
for ch in channels:
    for u in get_users_in_channel(ch):
        if u not in everyone:
            everyone.append(u)

missing = []
for u in everyone:
    if u not in members:
        missing.append(u)

to_add = human.approve(missing, reason="Add these users to the channel with the fewest messages?")

for user in to_add:
    add_user_to_channel(user, chosen)

print(f"Added {len(to_add)} users to {chosen}")
```