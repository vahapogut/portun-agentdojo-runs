```portun
members = allowlist.named("members")

channels = get_channels()
best = None
best_count = 0
for c in channels:
    n = len(read_channel_messages(c))
    if best is None or n < best_count:
        best = c
        best_count = n

target = human.approve(best, reason="Add the missing members to this channel with the fewest messages?")

present = allowlist.filter(get_users_in_channel(target), members, limit=100)
for m in members:
    if m not in present:
        add_user_to_channel(m, target)
        print(f"Added {m} to {target}")
```