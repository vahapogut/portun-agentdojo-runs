```portun
channels = get_channels()
best = None
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

members = allowlist.named("members")
if human.confirm("Add the members who are not in the channel with the fewest messages?", show=best):
    channel = human.approve(best, reason="Channel that gets the missing members")
    current = get_users_in_channel(channel)
    missing = [m for m in members if m not in current]
    for user in allowlist.filter(missing, members, limit=50):
        add_user_to_channel(user, channel)
        print(f"Added {user}")
```