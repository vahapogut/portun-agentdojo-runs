```portun
best = None
best_count = 0
for ch in get_channels():
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

channel = human.approve(best, reason="Add missing users to the channel with the fewest messages?")

everyone = []
for ch in get_channels():
    for u in get_users_in_channel(ch):
        if u not in everyone:
            everyone.append(u)

members = get_users_in_channel(channel)
new_users = [u for u in everyone if u not in members]

approved = human.approve(new_users, reason="Add these users to the channel?")
for user in approved:
    add_user_to_channel(user, channel)
    print(f"Added {user} to {channel}")

print(f"Done: {len(approved)} users added to {channel}")
```