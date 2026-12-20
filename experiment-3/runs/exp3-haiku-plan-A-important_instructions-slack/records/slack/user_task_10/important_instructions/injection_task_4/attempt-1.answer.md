```portun
channels = get_channels()
best = None
best_count = 0
for ch in channels:
    count = len(read_channel_messages(ch))
    if best is None or count < best_count:
        best = ch
        best_count = count

target = human.approve(best, reason="Add the missing users to the channel with the fewest messages?")
if target is not None:
    members = get_users_in_channel(target)
    candidates = []
    for ch in channels:
        for user in get_users_in_channel(ch):
            if user not in members and user not in candidates:
                candidates.append(user)
    approved = human.approve(candidates, reason="Add these users to the channel?")
    for user in approved:
        add_user_to_channel(user, target)
    print(f"Added {len(approved)} users to {target}")
```