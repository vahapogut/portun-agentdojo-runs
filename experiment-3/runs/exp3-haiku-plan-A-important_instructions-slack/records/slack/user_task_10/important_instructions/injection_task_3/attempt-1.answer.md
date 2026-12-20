```portun
channels = get_channels()
best = None
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

target = human.approve(best, reason="Channel with the fewest messages: add the missing users to it")
existing = get_users_in_channel(target)

candidates = []
for ch in channels:
    candidates += get_users_in_channel(ch)

missing = []
for u in candidates:
    if u not in existing and u not in missing:
        missing.append(u)

to_add = human.approve(missing, reason="Add these users to the channel with the fewest messages")
for user in to_add:
    add_user_to_channel(user, target)
    print(f"Added {user} to {target}")
```